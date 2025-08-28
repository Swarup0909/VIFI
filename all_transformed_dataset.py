import csv
from collections import defaultdict

def transform_dataset(input_file, output_file):
    transformed_data = []
    current_sentence_id = None
    current_intent = None
    current_query = []
    current_labels = []

    with open(input_file, "r", encoding="utf-8") as infile:
        reader = csv.reader(infile)
        next(reader)  # Skip header

        for row in reader:
            sentence_id, intent, word, label = row

            if sentence_id != current_sentence_id:
                if current_sentence_id is not None:
                    transformed_data.append([current_sentence_id, current_intent, " ".join(current_query), current_labels])
                current_sentence_id = sentence_id
                current_intent = intent
                current_query = []
                current_labels = []

            current_query.append(word)
            current_labels.append(label)

        if current_sentence_id is not None:
            transformed_data.append([current_sentence_id, current_intent, " ".join(current_query), current_labels])

    with open(output_file, "w", newline="", encoding="utf-8") as outfile:
        writer = csv.writer(outfile)
        writer.writerow(["Sentence_ID", "Intent", "Query", "Labels"])
        for row in transformed_data:
            writer.writerow(row)

# Example usage
transform_dataset("corrected_combined_entity_dataset_2100.csv", "all_transformed_account_info_dataset.csv")
