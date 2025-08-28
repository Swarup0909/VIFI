import pandas as pd

d1 = pd.read_csv("entity_account_info_dataset.csv")
d2 = pd.read_csv("entity_get_account_balance_dataset.csv")
d3 = pd.read_csv("entity_transaction_history_dataset.csv")
d4 = pd.read_csv("entity_fund_transfer_dataset.csv")
d5 = pd.read_csv("entity_fallback_dataset.csv")

# Concatenate the DataFrames by passing them in a list (without quotes).
combined_entity_dataset = pd.concat([d1, d2, d3, d4,d5], ignore_index=True)

# Optionally, save the combined dataset to a new CSV file.
combined_entity_dataset.to_csv("combined_entity_dataset.csv", index=False)

print("Combined dataset shape:", combined_entity_dataset.shape)
