import pandas as pd

# Load the combined entity dataset
df = pd.read_csv('combined_entity_dataset.csv')

# Create a new column for corrected Sentence_ID
sentence_id = 1  # Start Sentence_ID from 1

# Initialize a list to hold the corrected Sentence_IDs
corrected_sentence_ids = []

# Iterate through the dataset and update Sentence_IDs based on Sentence_ID continuity
for index, row in df.iterrows():
    # Add the current Sentence_ID for each row (word) of the sentence
    corrected_sentence_ids.append(sentence_id)

    # Check if it's the last row of the sentence (based on Sentence_ID in intent_data)
    if row['Sentence_ID'] != df.iloc[index + 1]['Sentence_ID'] if index + 1 < len(df) else None:
        sentence_id += 1  # Increment Sentence_ID for next sentence

# Add the corrected Sentence_IDs to the dataframe
df['Sentence_ID'] = corrected_sentence_ids

# Save the corrected dataset
df.to_csv('corrected_combined_entity_dataset_2100.csv', index=False)

# Check the first few rows to confirm the correction
print(df.head())
