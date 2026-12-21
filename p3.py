import numpy as np
import pandas as pd
from io import StringIO

# Create CSV dataset inside Python
csv_data = """Name,Maths,Science,English
A,80,75,85
B,90,85,88
C,70,65,72
D,85,80,90
E,95,90,92
F,60,70,65
G,75,78,80
H,88,82,86"""

# Read CSV data
df = pd.read_csv(StringIO(csv_data))

print("Dataset:")
print(df)

# Select numerical columns
data = df.select_dtypes(include=np.number)

# Calculate Mean
print("\nMean:")
print(np.mean(data, axis=0))

# Calculate Standard Deviation
print("\nStandard Deviation:")
print(np.std(data, axis=0))

# Calculate Correlation
print("\nCorrelation:")
print(data.corr())
