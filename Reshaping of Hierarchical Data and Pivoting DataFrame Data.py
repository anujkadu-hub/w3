import pandas as pd

# Create DataFrame
data = {
    'Name': ['Amit', 'Amit', 'Riya', 'Riya'],
    'Subject': ['Math', 'Science', 'Math', 'Science'],
    'Marks': [80, 90, 85, 95]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# Pivot DataFrame
pivot = df.pivot(
    index='Name',
    columns='Subject',
    values='Marks'
)

print("\nPivoted DataFrame:")
print(pivot)

# Hierarchical Data
hierarchical = df.set_index(['Name', 'Subject'])

print("\nHierarchical Data:")
print(hierarchical)

# Reshape using stack
print("\nStacked Data:")
print(pivot.stack())
