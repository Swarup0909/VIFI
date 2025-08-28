import random
import pandas as pd
from collections import Counter

# Define labels (only "O" for fallback intent)
unique_labels = ["O"]

# Expanded sample data for greater diversity (non-banking related)
sample_data = {
    "questions": [
        "what’s the weather like?", "how’s your day going?", "what time is it now?",
        "who won the game last night?", "where’s the nearest coffee shop?", "what’s the best movie to watch?",
        "how do I fix my computer?", "what’s the capital of Brazil?", "who invented the telephone?",
        "why is the sky blue?", "how far is the moon?", "what’s trending on social media?",
        "what’s the tallest mountain?", "how do birds fly?", "who wrote that book?",
        "where can I find good sushi?", "what’s the fastest car?", "how old is the Earth?",
        "why do cats purr?", "what’s the smell of rain like?", "who’s performing tonight?",
        "where’s the best hiking trail?", "how do you make chocolate?", "what’s the deepest ocean?",
        "why do stars twinkle?", "who painted the Mona Lisa?", "what’s the speed of light?",
        "where do pandas live?", "how does a rainbow form?", "what’s the largest desert?"
    ],
    "actions": [
        "order", "buy", "find", "recommend", "cook", "paint", "repair", "book",
        "download", "share", "plan", "write", "design", "explore", "listen",
        "dance", "build", "photograph", "teach", "draw", "ride", "clean",
        "organize", "plant", "sew", "discover", "watch", "climb", "invent",
        "mix", "deliver", "perform", "study", "travel", "collect"
    ],
    "objects": [
        "pizza", "car", "book", "phone", "laptop", "guitar", "cake", "ticket",
        "shoes", "camera", "map", "chair", "game", "movie", "plant", "jacket",
        "bike", "painting", "recipe", "gift", "hat", "clock", "dog", "lamp",
        "scarf", "boat", "drum", "ring", "pen", "puzzle", "kite", "radio",
        "bag", "mirror", "table", "flower", "sandwich", "telescope", "robot"
    ],
    "names": [
        "Alex", "Sam", "Taylor", "Jordan", "Casey", "Morgan", "Riley", "Avery",
        "Quinn", "Peyton", "Skyler", "Jamie", "Emerson", "Drew", "Robin",
        "Kai", "Harper", "Logan", "Sydney", "Elliot", "Zoe", "Parker", "Blake",
        "Reese", "Finley", "Cameron", "Dakota", "Sage", "Kendall", "Rowan",
        "Juniper", "Aspen", "Phoenix", "Marley", "Eden"
    ],
    "locations": [
        "park", "store", "beach", "city", "mountain", "library", "museum", "cafe",
        "forest", "mall", "river", "farm", "zoo", "theater", "gym", "lake",
        "airport", "market", "island", "village", "desert", "castle", "bridge",
        "hill", "valley", "harbor", "tower", "garden", "plaza", "canyon",
        "waterfall", "studio", "arena", "pier", "trail", "meadow", "swamp"
    ],
    "times": [
        "today", "tomorrow", "next week", "yesterday", "this afternoon", "next month",
        "last night", "this weekend", "next year", "last summer", "this morning",
        "tonight", "next Friday", "last Tuesday", "two days ago", "next spring",
        "last winter", "this evening", "next Thursday", "last month", "three weeks from now",
        "yesterday morning", "tomorrow night", "last weekend", "next fall", "this summer",
        "four days ago", "next Wednesday", "last year", "this Tuesday"
    ],
    "random_phrases": [
        "tell me a joke", "sing a song", "play a game", "what’s your favorite color?",
        "show me a magic trick", "read me a story", "pick a random number",
        "what’s the meaning of life?", "draw me a picture", "guess my age",
        "tell me about space", "what’s for dinner?", "find me a riddle",
        "what’s the tallest building?", "make up a poem", "tell me a secret",
        "what’s your favorite food?", "show me a dance move", "guess what I’m thinking",
        "tell me about dinosaurs", "what’s the best holiday?", "pick a card",
        "what’s the smallest animal?", "write me a letter", "imagine a new planet",
        "what’s the loudest sound?", "tell me a fairy tale", "what’s the best sport?",
        "show me a funny face", "what’s the oldest tree?"
    ]
}

# Expanded templates for fallback intent (no banking terms or entities)
templates = {
    "fallback()": {
        "questions": [
            ("{questions}", ["questions"]),
            ("Can you tell me {questions}", ["questions"]),
            ("Do you know {questions}", ["questions"]),
            ("I’m curious, {questions}", ["questions"]),
            ("What about {questions}", ["questions"]),
        ],
        "requests": [
            ("I want to {actions} a {objects}", ["actions", "objects"]),
            ("Can you {actions} something for {names}", ["actions", "names"]),
            ("Please {actions} me a {objects} at the {locations}", ["actions", "objects", "locations"]),
            ("I need someone to {actions} my {objects}", ["actions", "objects"]),
            ("Could you {actions} a {objects} for {names} at {locations}", ["actions", "objects", "names", "locations"]),
            ("Help me {actions} a {objects} {times}", ["actions", "objects", "times"]),
            ("I’d like to {actions} something at the {locations}", ["actions", "locations"]),
        ],
        "time_based": [
            ("What’s happening {times}?", ["times"]),
            ("Can we meet {times} at the {locations}?", ["times", "locations"]),
            ("What should I do {times}?", ["times"]),
            ("Is anything fun planned for {times} at {locations}?", ["times", "locations"]),
            ("Tell me what’s up {times}", ["times"]),
            ("What’s the plan for {times} at the {locations}?", ["times", "locations"]),
        ],
        "random": [
            ("{random_phrases}", ["random_phrases"]),
            ("Hey, {random_phrases}", ["random_phrases"]),
            ("What if I asked you to {random_phrases}", ["random_phrases"]),
            ("Try to {random_phrases} for {names}", ["random_phrases", "names"]),
            ("How about you {random_phrases} at {locations}?", ["random_phrases", "locations"]),
            ("I dare you to {random_phrases}", ["random_phrases"]),
        ]
    }
}

# Function to generate a labeled query
def generate_labeled_query(template, entities, intent, sample_data, sentence_id):
    query = template
    words = []
    labels = []
    
    # Replace placeholders with non-banking values
    entity_handlers = {
        "questions": lambda: random.choice(sample_data["questions"]),
        "actions": lambda: random.choice(sample_data["actions"]),
        "objects": lambda: random.choice(sample_data["objects"]),
        "names": lambda: random.choice(sample_data["names"]),
        "locations": lambda: random.choice(sample_data["locations"]),
        "times": lambda: random.choice(sample_data["times"]),
        "random_phrases": lambda: random.choice(sample_data["random_phrases"])
    }
    
    for entity in entities:
        if entity in entity_handlers:
            value = entity_handlers[entity]()
            query = query.replace(f"{{{entity}}}", value)
            words.extend(value.split())
            labels.extend(["O"] * len(value.split()))  # All words labeled "O"
    
    # Label all words as "O"
    query_words = query.split()
    final_labels = ["O"] * len(query_words)
    
    # Create flat structure
    flat_data = []
    for word, label in zip(query_words, final_labels):
        flat_data.append({
            "Sentence_ID": sentence_id,
            "Intent": intent,
            "Word": word,
            "Label": label
        })
    
    return flat_data

# Generate dataset
def generate_fallback_dataset(templates, sample_data, target_samples=10070):
    dataset = []
    label_counts = Counter()
    intent = "fallback()"
    
    # Flatten all templates
    all_templates = [(t, e) for cat, t_list in templates[intent].items() for t, e in t_list]
    
    print("Processing template groups:")
    for category in templates[intent].keys():
        print(f"Processing template group: {category}")
    
    # Generate samples with unique Sentence_IDs
    sentence_id = 1
    while len(dataset) < target_samples:
        template, entities = random.choice(all_templates)
        sample = generate_labeled_query(template, entities, intent, sample_data, sentence_id)
        dataset.extend(sample)
        label_counts.update([entry["Label"] for entry in sample])
        sentence_id += 1
    
    return dataset, label_counts, sentence_id - 1

# Run dataset generation
target_samples = 4070  # Match your previous total
dataset, label_counts, total_sentences = generate_fallback_dataset(templates, sample_data, target_samples=target_samples)

# Save to CSV in the requested format
df = pd.DataFrame(dataset, columns=["Sentence_ID", "Intent", "Word", "Label"])
df.to_csv("entity_fallback_dataset.csv", index=False)

# Print summary
print("\nDataset generation complete!")
print(f"Total sentences generated: {total_sentences}")
print(f"Total word entries: {len(dataset)}")
print("\nLabel distribution:")
for label, count in label_counts.items():
    print(f"{label}: {count}")
print("\nDataset saved to 'entity_fallback_dataset.csv'")

# Print a few sample rows
print("\nSample rows from the dataset:")
for i in range(min(10, len(dataset))):
    print(f"Sentence_ID: {dataset[i]['Sentence_ID']}, Intent: {dataset[i]['Intent']}, Word: {dataset[i]['Word']}, Label: {dataset[i]['Label']}")