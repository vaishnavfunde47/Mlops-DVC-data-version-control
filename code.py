import pandas as pd
import os

# Create sample data
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["New York", "Los Angeles", "Chicago"]
}

# Convert dictionary to DataFrame
df = pd.DataFrame(data)

# Add a new row
new_row = {
    "Name": "Vaishnav",
    "Age": 22,
    "City": "Ahilyanagar"
}

df.loc[len(df.index)] = new_row

# Create 'data' folder if it doesn't exist
data_dir = "data"
os.makedirs(data_dir, exist_ok=True)

# File path
file_path = os.path.join(data_dir, "sample_data.csv")

# Save DataFrame to CSV
df.to_csv(file_path, index=False)

print("CSV file saved successfully!")
print(df)