import pandas as pd

# Create sample data
data = {
    "Name": ["John", "Alice", "Bob"],
    "Age": [25, 30, 28],
    "City": ["New York", "London", "Sydney"]
}

# Create a DataFrame
df = pd.DataFrame(data)

# Save as CSV
df.to_csv("data.csv", index=False)

print("CSV file 'data.csv' created successfully.")