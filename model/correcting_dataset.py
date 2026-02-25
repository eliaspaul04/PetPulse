import pandas as pd
import numpy as np

# Load your dataset
df = pd.read_csv("data/corrected_dataset.csv")

# Apply custom rounding logic:
# If decimal < 0.5 → floor, else → ceil (including 0.5 → ceil)
df['Age'] = df['Age'].apply(lambda x: int(np.floor(x)) if (x % 1) < 0.5 else int(np.ceil(x)))
df['Duration_Days'] = df['Duration_Days'].apply(lambda x: int(np.floor(x)) if (x % 1) < 0.5 else int(np.ceil(x)))

# Save it back to the same CSV file
df.to_csv("corrected_dataset.csv", index=False)

print("✅ Age and Duration_Days rounded and saved to corrected_dataset.csv")
