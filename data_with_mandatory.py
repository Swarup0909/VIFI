import pandas as pd
import ast

def process_csv(file_path, output_path):
    # Load CSV file
    df = pd.read_csv(file_path)

    mandatory_labels = []

    for _, row in df.iterrows():
        labels = ast.literal_eval(row['Labels'])  # Convert string to list

        if row['Intent'] == "fund_transfer()":  # Only apply for fund_transfer
            has_amount = any(label.startswith("B-amount") for label in labels)
            has_recipient = any(label.startswith("B-recipient_name") for label in labels)

            mandatory_labels.append([int(has_amount), int(has_recipient)])
        else:
            mandatory_labels.append([0, 0])  # Default for other intents

    df['Mandatory Fields'] = mandatory_labels

    # Save the processed CSV
    df.to_csv(output_path, index=False)
    print(f"Processed file saved to {output_path}")

# Example usage
input_csv = "all_transformed_account_info_dataset.csv"  # Replace with your actual file path
output_csv = "data_with_mandatory_fields_check.csv"
process_csv(input_csv, output_csv)
