import random
import csv
from collections import Counter

# -----------------------------------------------------------
# 1 . Define diverse template categories for fund_transfer intent .
# -----------------------------------------------------------
template_categories_fund_transfer = {
    "all_entities": [
        # Basic Fund Transfer Requests
    ("Transfer {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Send {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Please transfer {amount} for {recipient_name}", ["amount", "recipient_name"]),
    ("Make a payment of {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Pay {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("I want to send {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Can you transfer {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("Move {amount} to {recipient_name}'s account", ["amount", "recipient_name"]),
    ("I'd like to send {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Please make a transfer of {amount} for {recipient_name}", ["amount", "recipient_name"]),

    # Variations with Urgency or Request Modifiers
    ("Quickly transfer {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Immediately send {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Can you quickly move {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("I need to send {amount} to {recipient_name} now", ["amount", "recipient_name"]),
    ("Urgently pay {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Transfer {amount} to {recipient_name} ASAP", ["amount", "recipient_name"]),
    ("Kindly send {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Please move {amount} to {recipient_name} now", ["amount", "recipient_name"]),
    ("Could you process {amount} for {recipient_name} immediately?", ["amount", "recipient_name"]),
    ("I need {amount} sent to {recipient_name} urgently", ["amount", "recipient_name"]),

    # Polite and Formal Requests
    ("Would you kindly transfer {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("Could you send {amount} to {recipient_name}, please?", ["amount", "recipient_name"]),
    ("I would like to request a transfer of {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Please ensure {amount} is sent to {recipient_name}", ["amount", "recipient_name"]),
    ("Kindly arrange a payment of {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("I request you to send {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Would it be possible to move {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("I’d appreciate it if you could transfer {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Please initiate a transfer of {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Can you handle a transfer of {amount} for {recipient_name}?", ["amount", "recipient_name"]),

    # Questions and Indirect Requests
    ("Is it possible to transfer {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("How can I send {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("Could you confirm if I can transfer {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("What’s the best way to send {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("Can you process {amount} for {recipient_name} now?", ["amount", "recipient_name"]),
    ("Do I have enough balance to transfer {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("Let me know how to transfer {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("I want to make a payment of {amount} to {recipient_name}, how?", ["amount", "recipient_name"]),
    ("Is there a way to send {amount} to {recipient_name} instantly?", ["amount", "recipient_name"]),
    ("What’s the fastest way to move {amount} to {recipient_name}?", ["amount", "recipient_name"]),

    # Additional Variations with Context
    ("Send {amount} to {recipient_name} for the bill", ["amount", "recipient_name"]),
    ("Transfer {amount} to {recipient_name} for rent", ["amount", "recipient_name"]),
    ("Please make a payment of {amount} to {recipient_name} for groceries", ["amount", "recipient_name"]),
    ("Move {amount} to {recipient_name} as a gift", ["amount", "recipient_name"]),
    ("I need to send {amount} to {recipient_name} for medical expenses", ["amount", "recipient_name"]),
    ("Send {amount} to {recipient_name} for school fees", ["amount", "recipient_name"]),
    ("Can you transfer {amount} to {recipient_name} for their birthday?", ["amount", "recipient_name"]),
    ("Pay {amount} to {recipient_name} for the services provided", ["amount", "recipient_name"]),
    ("I want to send {amount} to {recipient_name} as a loan repayment", ["amount", "recipient_name"]),
    ("Move {amount} to {recipient_name} for the car repair", ["amount", "recipient_name"]),

    # Different Sentence Structures
    ("{amount} should be sent to {recipient_name}", ["amount", "recipient_name"]),
    ("The amount {amount} needs to go to {recipient_name}", ["amount", "recipient_name"]),
    ("{recipient_name} should receive {amount} from me", ["amount", "recipient_name"]),
    ("{amount} has to be transferred to {recipient_name}", ["amount", "recipient_name"]),
    ("I’m transferring {amount} to {recipient_name} now", ["amount", "recipient_name"]),
    ("Get {amount} moved to {recipient_name}", ["amount", "recipient_name"]),
    ("Process {amount} for {recipient_name}", ["amount", "recipient_name"]),
    ("{amount} must be sent to {recipient_name} today", ["amount", "recipient_name"]),
    ("I authorize a transfer of {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Let’s send {amount} to {recipient_name} now", ["amount", "recipient_name"]),

    # Miscellaneous Variations
    ("I owe {recipient_name} {amount}, please transfer it", ["amount", "recipient_name"]),
    ("Help me send {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("{recipient_name} is waiting for {amount}, send it now", ["amount", "recipient_name"]),
    ("Complete the transaction of {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Start a payment of {amount} to {recipient_name}", ["amount", "recipient_name"]),
    ("Let’s process {amount} for {recipient_name}", ["amount", "recipient_name"]),
    ("Send {amount} as a quick payment to {recipient_name}", ["amount", "recipient_name"]),
    ("Pay {amount} instantly to {recipient_name}", ["amount", "recipient_name"]),
    ("Direct {amount} to {recipient_name}’s account", ["amount", "recipient_name"]),
    ("Book a transfer of {amount} to {recipient_name}", ["amount", "recipient_name"])
    ],
    "single_entity": [
        ("Transfer {amount} .", ["amount"]),
    ("Send {amount} now .", ["amount"]),
    ("Please transfer {amount} .", ["amount"]),
    ("I want to send {amount} .", ["amount"]),
    ("Can you send {amount}?", ["amount"]),
    ("Send {amount} immediately .", ["amount"]),
    ("Please make a transfer of {amount} .", ["amount"]),
    ("I would like to transfer {amount} .", ["amount"]),
    ("Make a payment of {amount} .", ["amount"]),
    ("Send {amount} to the account .", ["amount"]),
    ("Move {amount} to my savings .", ["amount"]),
    ("Process {amount} transfer now .", ["amount"]),
    ("Quickly transfer {amount} .", ["amount"]),
    ("Immediately send {amount} .", ["amount"]),
    ("I authorize a payment of {amount} .", ["amount"]),
    ("Book a transaction of {amount} .", ["amount"]),
    ("Schedule a transfer of {amount} .", ["amount"]),
    ("How do I send {amount}?", ["amount"]),
    ("Is it possible to transfer {amount} now?", ["amount"]),
    ("I need to send {amount} urgently .", ["amount"]),
    ("Move {amount} to my checking account .", ["amount"]),
    ("Transfer exactly {amount} .", ["amount"]),
    ("Can you confirm a transfer of {amount}?", ["amount"]),
    ("Please ensure {amount} is sent .", ["amount"]),
    ("Is there a way to send {amount} right now?", ["amount"]),
    ("Transfer {amount} to my linked account .", ["amount"]),
    ("Pay {amount} from my balance .", ["amount"]),
    ("Send {amount} from my main account .", ["amount"]),
    ("Process a transaction of {amount} .", ["amount"]),
    ("How quickly can you send {amount}?", ["amount"]),

    # Fund Transfers with Only {recipient_name}
    ("Send money to {recipient_name} .", ["recipient_name"]),
    ("Please transfer funds to {recipient_name} .", ["recipient_name"]),
    ("Can you send money to {recipient_name}?", ["recipient_name"]),
    ("I want to send money to {recipient_name} .", ["recipient_name"]),
    ("Please send money to {recipient_name} as soon as possible .", ["recipient_name"]),
    ("Send funds to {recipient_name} .", ["recipient_name"]),
    ("Immediately pay {recipient_name} .", ["recipient_name"]),
    ("Move cash to {recipient_name} .", ["recipient_name"]),
    ("I need to transfer funds to {recipient_name} .", ["recipient_name"]),
    ("Make a payment to {recipient_name} .", ["recipient_name"]),
    ("I would like to transfer money to {recipient_name} .", ["recipient_name"]),
    ("Can you send money to {recipient_name} right now?", ["recipient_name"]),
    ("How do I transfer money to {recipient_name}?", ["recipient_name"]),
    ("Is it possible to send money to {recipient_name}?", ["recipient_name"]),
    ("Send cash to {recipient_name} .", ["recipient_name"]),
    ("Please process a payment to {recipient_name} .", ["recipient_name"]),
    ("I authorize a payment to {recipient_name} .", ["recipient_name"]),
    ("Make a transaction to {recipient_name} .", ["recipient_name"]),
    ("Move funds to {recipient_name} today .", ["recipient_name"]),
    ("Send a transfer to {recipient_name} now .", ["recipient_name"]),
    ("Process an instant payment for {recipient_name} .", ["recipient_name"]),
    ("I want to move money to {recipient_name} .", ["recipient_name"]),
    ("Do I have enough balance to send money to {recipient_name}?", ["recipient_name"]),
    ("Ensure a transfer is made to {recipient_name} .", ["recipient_name"]),
    ("Schedule a fund transfer for {recipient_name} .", ["recipient_name"]),
    ("Let me know how to send funds to {recipient_name} .", ["recipient_name"]),
    ("I need to make a quick transfer to {recipient_name} .", ["recipient_name"]),
    ("How soon can you send money to {recipient_name}?", ["recipient_name"]),
    ("Send a transaction for {recipient_name} .", ["recipient_name"]),
    ("Process {recipient_name}’s payment now .", ["recipient_name"])
    ],
    "combination_entities": [
        ("Transfer {amount} to {recipient_name} .", ["amount", "recipient_name"]),
    ("Send {amount} to {recipient_name} now .", ["amount", "recipient_name"]),
    ("Please transfer {amount} for {recipient_name} .", ["amount", "recipient_name"]),
    ("Make a payment of {amount} to {recipient_name} .", ["amount", "recipient_name"]),
    ("I want to send {amount} to {recipient_name} .", ["amount", "recipient_name"]),
    ("Can you transfer {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("Move {amount} to {recipient_name}'s account .", ["amount", "recipient_name"]),
    ("Please make a transfer of {amount} for {recipient_name} .", ["amount", "recipient_name"]),
    ("Pay {amount} to {recipient_name} .", ["amount", "recipient_name"]),
    ("I'd like to send {amount} to {recipient_name} .", ["amount", "recipient_name"]),
    ("Send {amount} to {recipient_name} as soon as possible .", ["amount", "recipient_name"]),
    ("Can you quickly move {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("I need {amount} sent to {recipient_name} urgently .", ["amount", "recipient_name"]),
    ("Could you process {amount} for {recipient_name} immediately?", ["amount", "recipient_name"]),
    ("Transfer exactly {amount} to {recipient_name} .", ["amount", "recipient_name"]),
    ("I authorize a payment of {amount} to {recipient_name} .", ["amount", "recipient_name"]),
    ("Complete the transaction of {amount} to {recipient_name} .", ["amount", "recipient_name"]),
    ("I request you to send {amount} to {recipient_name} .", ["amount", "recipient_name"]),
    ("Move {amount} to {recipient_name} for a quick payment .", ["amount", "recipient_name"]),
    ("Please process {amount} for {recipient_name} today .", ["amount", "recipient_name"]),
    ("Send {amount} to {recipient_name} right away .", ["amount", "recipient_name"]),
    ("Can you ensure {amount} is sent to {recipient_name}?", ["amount", "recipient_name"]),
    ("How quickly can you transfer {amount} to {recipient_name}?", ["amount", "recipient_name"]),
    ("Send {amount} to {recipient_name} instantly .", ["amount", "recipient_name"]),
    ("I need to pay {recipient_name} {amount} now .", ["amount", "recipient_name"]),
    ("Please schedule {amount} for {recipient_name} .", ["amount", "recipient_name"]),
    ("Book a payment of {amount} to {recipient_name} .", ["amount", "recipient_name"]),
    ("Process {amount} to {recipient_name} via instant transfer .", ["amount", "recipient_name"]),
    ("Move {amount} to {recipient_name} without delay .", ["amount", "recipient_name"])
    ],
    "no_entity": [
        ("I want to transfer money", []),
    ("Please send the funds", []),
    ("Initiate the transfer", []),
    ("Transfer funds immediately", []),
    ("Make a money transfer", []),
    ("Send the payment now", []),
    ("Process the transaction", []),
    ("Start the fund transfer", []),
    ("Move money to another account", []),
    ("Execute the transfer request", []),
    ("Begin the transfer process", []),
    ("I need to send money", []),
    ("Can you process a transfer?", []),
    ("I’d like to initiate a fund transfer", []),
    ("Make a bank transfer for me", []),
    ("Start processing my transaction", []),
    ("Move my money to another account", []),
    ("Please complete a transfer", []),
    ("Help me send money", []),
    ("I need to make a payment", []),
    ("Can you help me transfer funds?", []),
    ("Send some funds to another account", []),
    ("Let’s proceed with a transfer", []),
    ("I’d like to move some money", []),
    ("Process my transfer now", []),
    ("How do I make a transfer?", []),
    ("I want to send money somewhere", []),
    ("Transfer my balance to another account", []),
    ("Set up a fund transfer for me", []),
    ("Arrange for a money transfer", [])
    ]
}


# -----------------------------------------------------------
# 2. Entity configurations for fund_transfer intent.
# -----------------------------------------------------------
recipient_names = [
    "John Doe", "Jane Smith", "Alice Johnson", "Bob Brown", "Charlie Davis"
]

def generate_amount():
    # Generate a random amount between 100 and 10000 dollars.
    return f"{random.randint(100, 10000)}"

# -----------------------------------------------------------
# 3. Labeling function for token-level annotations.
# -----------------------------------------------------------
def label_sentence(sentence, entities):
    """
    Given a sentence and a dictionary of entity values,
    generate token-level labels for the following entities:
      - amount
      - recipient_name
    """
    words = sentence.split()
    labels = ["O"] * len(words)
    cleaned_words = [word.strip(".,?!").lower() for word in words]

    def label_entity(entity_key, label_prefix):
        if entity_key in entities:
            entity_value = str(entities[entity_key]).lower()  # Ensure string format
            entity_parts = entity_value.split()
            for i in range(len(cleaned_words) - len(entity_parts) + 1):
                if cleaned_words[i:i+len(entity_parts)] == entity_parts:
                    labels[i] = f"B-{label_prefix}"
                    for j in range(1, len(entity_parts)):
                        labels[i+j] = f"I-{label_prefix}"
                    break

    # Update function calls to ensure "I-amount" is included
    label_entity("amount", "amount")  # Now correctly assigns I-amount
    label_entity("recipient_name", "recipient_name")

    return words, labels


# -----------------------------------------------------------
# 4. Function to generate the full diverse fund_transfer dataset.
# -----------------------------------------------------------
def generate_fund_transfer_dataset(samples_per_category):
    full_dataset = []
    label_counter = Counter()
    sentence_id = 1

    for group, templates in template_categories_fund_transfer.items():
        print(f"Processing template group: {group}")
        if group == "no_entity":
            samples_per_category = round((samples_per_category/100)*70)
        for _ in range(samples_per_category):
            template, required_entities = random.choice(templates)
            entities = {
                "amount": generate_amount(),
                "recipient_name": random.choice(recipient_names)
            }
            try:
                if required_entities:
                    sentence = template.format(**{k: entities[k] for k in required_entities})
                else:
                    sentence = template
            except KeyError as e:
                print(f"Skipping template due to missing key: {e}")
                continue

            words, labels = label_sentence(sentence, entities)
            label_counter.update(labels)

            for word, label in zip(words, labels):
                full_dataset.append([
                    sentence_id,
                    "fund_transfer()",
                    word,
                    label
                ])
            sentence_id += 1

    return full_dataset, label_counter

# -----------------------------------------------------------
# 5. Generate dataset and save to CSV.
# -----------------------------------------------------------
dataset, label_counts = generate_fund_transfer_dataset(samples_per_category=1100)

with open("entity_fund_transfer_dataset.csv", "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Sentence_ID", "Intent", "Word", "Label"])
    writer.writerows(dataset)

print("\nDataset generation complete!")
print(f"Total sentences generated: {dataset[-1][0] if dataset else 0}")
print(f"Total word entries: {len(dataset)}")
print("\nLabel distribution:")
for label, count in label_counts.most_common():
    print(f"{label}: {count}")
print("\nDataset saved to 'entity_fund_transfer_dataset.csv'")