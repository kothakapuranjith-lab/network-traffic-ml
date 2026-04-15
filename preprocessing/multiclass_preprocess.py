import os
import numpy as np
import pandas as pd
import joblib

from sklearn.preprocessing import LabelEncoder, StandardScaler

# =========================
# PATH SETUP
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
MODEL_DIR = os.path.join(BASE_DIR, "..", "model")

os.makedirs(MODEL_DIR, exist_ok=True)

# =========================
# AUTO LOAD ALL CSV FILES
# =========================
dataframes = []

print("📂 Loading datasets...")

for file in os.listdir(DATA_DIR):
    if file.endswith(".csv") and "multiclass_processed_data" not in file:
        path = os.path.join(DATA_DIR, file)

        print(f"✅ Loading: {file}")

        df = pd.read_csv(path)
        df.columns = df.columns.str.strip()

        dataframes.append(df)

if not dataframes:
    raise ValueError("❌ No CSV files found in data folder!")

# =========================
# MERGE DATA
# =========================
df = pd.concat(dataframes, ignore_index=True)

print("\n✅ All datasets merged")
print("Shape:", df.shape)

# =========================
# DROP IDENTIFIER COLUMNS
# =========================
drop_cols = [
    'Flow ID', 'Source IP', 'Destination IP',
    'Source Port', 'Destination Port', 'Timestamp'
]
df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)

# =========================
# CLEAN DATA
# =========================
df.replace([np.inf, -np.inf], np.nan, inplace=True)
df.dropna(inplace=True)

print("After cleaning:", df.shape)

# =========================
# FIX LABELS
# =========================
def map_labels(label):
    label = str(label)

    if label == "BENIGN":
        return "BENIGN"
    elif "DDoS" in label or "DoS" in label:
        return "DDoS"
    elif "PortScan" in label:
        return "PortScan"
    elif "Patator" in label:
        return "BruteForce"
    elif "Web Attack" in label:
        return "Web Attack"
    else:
        return "Other"

df["Attack_Type"] = df["Label"].apply(map_labels)

# Remove unwanted
df = df[df["Attack_Type"] != "Other"]

print("\n📊 Class Distribution:")
print(df["Attack_Type"].value_counts())

# =========================
# ENCODE LABELS
# =========================
label_encoder = LabelEncoder()
df["Encoded_Label"] = label_encoder.fit_transform(df["Attack_Type"])

joblib.dump(label_encoder, os.path.join(MODEL_DIR, "multiclass_label_encoder.pkl"))

# =========================
# FEATURES
# =========================
X = df.drop(columns=["Label", "Attack_Type", "Encoded_Label"])
y = df["Encoded_Label"]

# =========================
# SCALE
# =========================
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

joblib.dump(scaler, os.path.join(MODEL_DIR, "multiclass_scaler.pkl"))

# =========================
# SAVE FEATURE ORDER
# =========================
joblib.dump(X.columns.tolist(), os.path.join(MODEL_DIR, "feature_columns.pkl"))

# =========================
# SAVE FINAL DATASET
# =========================
processed_df = pd.DataFrame(X_scaled, columns=X.columns)
processed_df["Label"] = y.reset_index(drop=True)

output_path = os.path.join(DATA_DIR, "multiclass_processed_data.csv")
processed_df.to_csv(output_path, index=False)

print("\n✅ Preprocessing complete!")
print("Final dataset:", processed_df.shape)