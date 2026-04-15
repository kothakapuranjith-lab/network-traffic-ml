import os
import pandas as pd

# =========================
# PATH SETUP
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")

# =========================
# LOAD ALL CSV FILES
# =========================
dataframes = []

print("📂 Scanning data folder...")

for file in os.listdir(DATA_DIR):
    if file.endswith(".csv"):
        path = os.path.join(DATA_DIR, file)

        print(f"✅ Loading: {file}")

        df = pd.read_csv(path)
        df.columns = df.columns.str.strip()

        dataframes.append(df)

# =========================
# CHECK
# =========================
if not dataframes:
    raise ValueError("❌ No CSV files found!")

df = pd.concat(dataframes, ignore_index=True)

print("\n✅ All datasets loaded")
print("Shape:", df.shape)

print("\n📊 Label Distribution:")
print(df["Label"].value_counts())