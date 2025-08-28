import tensorflow as tf
import numpy as np
from transformers import RobertaTokenizerFast, TFRobertaModel
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.layers import Dense, Dropout, Input, Bidirectional, LSTM, Conv1D, TimeDistributed, Layer, MultiHeadAttention

# Custom embedding layer for DistilRoBERTa
@tf.keras.utils.register_keras_serializable()
class TransformerEmbedding(tf.keras.layers.Layer):
    def __init__(self, model_name="distilroberta-base", **kwargs):
        super().__init__(**kwargs)
        self.transformer = TFRobertaModel.from_pretrained(model_name)
        self.transformer.trainable = True

    def call(self, inputs, training=False):
        input_ids, attention_mask = inputs
        outputs = self.transformer(input_ids=input_ids, attention_mask=attention_mask, training=training)
        return outputs.last_hidden_state

# Extract CLS token
@tf.keras.utils.register_keras_serializable()
class ExtractCLS(tf.keras.layers.Layer):
    def call(self, inputs):
        return inputs[:, 0, :]

# Squeeze layer (now properly registered)
@tf.keras.utils.register_keras_serializable()
class SqueezeLayer(tf.keras.layers.Layer):
    def call(self, inputs):
        return tf.squeeze(inputs, axis=1)

# Intent feedback layer with attention
@tf.keras.utils.register_keras_serializable()
class IntentFeedbackLayer(tf.keras.layers.Layer):
    def __init__(self, max_length, **kwargs):
        super().__init__(**kwargs)
        self.max_length = max_length
        self.dense = Dense(64, activation="relu")
        self.attention = MultiHeadAttention(num_heads=4, key_dim=32)
        self.weight = None

    def build(self, input_shape):
        self.weight = self.add_weight(
            name="intent_weight",
            shape=(),
            initializer="ones",
            trainable=True
        )
        super().build(input_shape)

    def call(self, inputs):
        entity_features, intent_output = inputs
        intent_projected = self.dense(intent_output) * self.weight
        intent_expanded = tf.expand_dims(intent_projected, axis=1)
        intent_expanded = tf.tile(intent_expanded, [1, self.max_length, 1])
        attended_features = self.attention(entity_features, intent_expanded)
        combined = tf.concat([entity_features, attended_features], axis=-1)
        return combined

    def get_config(self):
        config = super().get_config()
        config.update({"max_length": self.max_length})
        return config

# Focal loss for entity head
@tf.keras.utils.register_keras_serializable()
def focal_entity_loss(y_true, y_pred, gamma=2.0, alpha=0.75):
    y_true_one_hot = tf.one_hot(tf.cast(y_true, tf.int32), depth=len(entity_classes))
    ce_loss = tf.keras.losses.categorical_crossentropy(y_true_one_hot, y_pred)
    p_t = tf.reduce_sum(y_true_one_hot * y_pred, axis=-1)
    modulating_factor = tf.pow(1.0 - p_t, gamma)
    class_weights = tf.constant([0.1 if i == label_encoder.transform(["O"])[0] else 1.0 
                                 for i in range(len(entity_classes))], dtype=tf.float32)
    sample_weights = tf.gather(class_weights, tf.cast(y_true, tf.int32))
    return tf.reduce_mean(alpha * modulating_factor * ce_loss * sample_weights)

# Initialize tokenizer and encoders
tokenizer = RobertaTokenizerFast.from_pretrained("distilroberta-base")
intent_classes = ['fund_transfer()', 'fetch_transaction_history()', 'get_account_balance()', 'get_account_info()', 'fallback()']
entity_classes = [
    'O', 'B-transaction_type', 'B-account_no', 'I-account_no', 'B-account_type',
    'B-no_start', 'B-account_start', 'I-account_start', 'B-no_end', 'B-account_end', 'I-account_end',
    'B-time_range', 'I-time_range', 'B-duration', 'I-duration', 'B-count', 'I-count',
    'B-amount', 'B-recipient_name', 'I-recipient_name', 'I-amount', 'I-account_type',
    "B-Modifier", "B-Count", "B-Period", "I-Modifier", "I-Period", "I-Count", "I-transaction_type", "I-no_end"
]
intent_encoder = LabelEncoder()
intent_encoder.fit(intent_classes)
label_encoder = LabelEncoder()
label_encoder.fit(entity_classes)

# Load model
loaded_model = tf.keras.models.load_model(
    "multitask_distilroberta_modelcp_100_epochs.keras",
    custom_objects={
        "TransformerEmbedding": TransformerEmbedding,
        "ExtractCLS": ExtractCLS,
        "SqueezeLayer": SqueezeLayer,
        "IntentFeedbackLayer": IntentFeedbackLayer,
        "focal_entity_loss": focal_entity_loss
    }
)
print("Model loaded successfully.")

# Test function
def predict_intent_entities_mandatory(query, model, tokenizer, intent_encoder, label_encoder, max_length=32):
    tokenized = tokenizer(query, padding="max_length", truncation=True, max_length=max_length, return_tensors="tf")
    input_ids = tokenized["input_ids"]
    attention_mask = tokenized["attention_mask"]
    predictions = model.predict({"input_ids": input_ids, "attention_mask": attention_mask})

    # Process intent
    intent_pred = np.argmax(predictions[0], axis=1)[0]
    intent_label = intent_encoder.inverse_transform([intent_pred])[0]

    # Process entities
    entity_pred = np.argmax(predictions[1], axis=-1)[0]
    tokens = tokenizer.convert_ids_to_tokens(input_ids[0])
    entity_labels = label_encoder.inverse_transform(entity_pred)

    # Mask padding and enforce "O" for fallback()
    attention_mask_np = attention_mask.numpy()[0]
    entity_labels = [
        "O" if mask == 0 or (intent_label == "fallback()" and token not in ["<s>", "</s>"])
        else label
        for token, label, mask in zip(tokens, entity_labels, attention_mask_np)
    ]

    # Enforce BIO constraints
    for i in range(1, len(entity_labels)):
        if entity_labels[i].startswith("I-") and not entity_labels[i-1].startswith(("B-", "I-")):
            entity_labels[i] = "O"
        elif entity_labels[i].startswith("I-") and entity_labels[i-1].startswith(("B-", "I-")) and entity_labels[i][2:] != entity_labels[i-1][2:]:
            entity_labels[i] = "O"

    # Extract entities
    entities = {}
    current_entity = None
    current_value = ""
    for token, label in zip(tokens, entity_labels):
        token_clean = token.lstrip("Ġ")  # Handle RoBERTa’s BPE tokens
        if token in ["<s>", "</s>", "<pad>"]:
            if current_entity:
                entities[current_entity] = current_value.strip()
            current_entity = None
            current_value = ""
            continue
        if label.startswith("B-"):
            if current_entity:
                entities[current_entity] = current_value.strip()
            current_entity = label[2:]
            current_value = token_clean
        elif label.startswith("I-") and current_entity and label[2:] == current_entity:
            current_value += " " + token_clean
        else:
            if current_entity:
                entities[current_entity] = current_value.strip()
            current_entity = None
            current_value = ""
    if current_entity:
        entities[current_entity] = current_value.strip()

    # Process mandatory fields
    mandatory_pred = predictions[2][0]  # Shape: [2] for amount, recipient_name
    mandatory_fields = {
        "fund_transfer()": ["amount", "recipient_name"],
        "fetch_transaction_history()": ["account_type"],
        "get_account_balance()": ["account_no"],
        "get_account_info()": ["account_type"]
    }
    warnings = []
    if intent_label in mandatory_fields:
        required_fields = mandatory_fields[intent_label]
        mandatory_dict = {"amount": mandatory_pred[0], "recipient_name": mandatory_pred[1]}
        for i, field in enumerate(["amount", "recipient_name"]):
            if field in required_fields:
                if mandatory_pred[i] > 0.5 and field not in entities:
                    warnings.append(f"Missing mandatory field: {field}")

    # Output results
    print(f"\nDebugging Query: {query}")
    print("Token\t\tPredicted Label")
    print("--------------------------------")
    for token, label in zip(tokens, entity_labels):
        print(f"{token:<15}\t{label}")
    print(f"\nUser Query: {query}")
    print(f"Predicted Intent: {intent_label}")
    print(f"Predicted Entities: {entities if entities else '{}'}")
    print(f"Predicted Mandatory Field Probabilities: {dict(zip(['amount', 'recipient_name'], mandatory_pred))}")
    if warnings:
        print("Warnings (Missing Mandatory Fields):")
        for warning in warnings:
            print(f"  - {warning}")

# Test queries
test_queries = [
    "show my last 50 transactions for saving account",
    "show my account balance for my account 123456787564532",
    "show my transaction from 2 Jan to 13 mar",
    "show my account infoamtion for my saving account",
    "transfer 1500",
    "hello how are you"
]

for query in test_queries:
    predict_intent_entities_mandatory(query, loaded_model, tokenizer, intent_encoder, label_encoder)

print("Testing complete.")