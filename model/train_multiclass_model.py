import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

# =========================
# PATH SETUP
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "multiclass_processed_data.csv")

# =========================
# LOAD DATA
# =========================
df = pd.read_csv(DATA_PATH)

print("✅ Dataset loaded:", df.shape)

# =========================
# FEATURES & LABEL
# =========================
X = df.drop("Label", axis=1)
y = df["Label"]   # 🔥 Already encoded (DO NOT re-encode)

# =========================
# TRAIN TEST SPLIT
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# =========================
# TRAIN MODEL (🔥 FIXED)
# =========================
print("\n🚀 Training Random Forest model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"   # 🔥 CRITICAL FIX
)

model.fit(X_train, y_train)

# =========================
# EVALUATION
# =========================
y_pred = model.predict(X_test)

print("\n📊 Model Evaluation:")
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# =========================
# SAVE MODEL
# =========================
joblib.dump(model, os.path.join(BASE_DIR, "multiclass_rf_model.pkl"))

print("\n✅ Model saved successfully!")