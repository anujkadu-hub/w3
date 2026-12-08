import pandas as pd

# Create a Series
s = pd.Series([10, 20, 30, 40, 50])

print("Series:")
print(s)

print("First Element:", s[0])
print("First Three Elements:")
print(s.head(3))

print("Sum:", s.sum())
print("Mean:", s.mean())
print("Maximum:", s.max())
print("Minimum:", s.min())
print("Sorted Series:")
print(s.sort_values())
