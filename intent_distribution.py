import pandas as pd 
import numpy as np 

df = pd.read_csv("data_with_mandatory_fields_check.csv")

intent_counts = df["Intent"].value_counts()
print("Intent distribution")
for intent,count in intent_counts.items():
    print(f"{intent}:{count}")
