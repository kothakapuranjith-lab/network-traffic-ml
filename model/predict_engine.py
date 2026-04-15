import os
import pandas as pd
import numpy as np
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# =========================
# LOAD MODEL FILES
# =========================
model = joblib.load(os.path.join(BASE_DIR, "multiclass_rf_model.pkl"))
scaler = joblib.load(os.path.join(BASE_DIR, "multiclass_scaler.pkl"))
encoder = joblib.load(os.path.join(BASE_DIR, "multiclass_label_encoder.pkl"))
feature_columns = joblib.load(os.path.join(BASE_DIR, "feature_columns.pkl"))  # 🔥 IMPORTANT

print("✅ Model, scaler, encoder, and feature columns loaded.")


# =========================
# MAIN FUNCTION
# =========================
def analyze_traffic(csv_path):

    df = pd.read_csv(csv_path)
    df.columns = df.columns.str.strip()

    # -------------------------
    # DROP IDENTIFIER COLUMNS
    # -------------------------
    drop_cols = [
        'Flow ID', 'Source IP', 'Destination IP',
        'Source Port', 'Destination Port', 'Timestamp'
    ]
    df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)

    # -------------------------
    # HANDLE INVALID VALUES
    # -------------------------
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df.dropna(inplace=True)

    # -------------------------
    # REMOVE LABEL IF PRESENT
    # -------------------------
    X = df.drop("Label", axis=1, errors="ignore")

    # -------------------------
    # FEATURE ALIGNMENT (CRITICAL FIX)
    # -------------------------
    missing_features = [col for col in feature_columns if col not in X.columns]

    if missing_features:
        raise ValueError(f"❌ Missing features in uploaded data: {missing_features[:5]}")

    X = X[feature_columns]

    # -------------------------
    # SCALE FEATURES
    # -------------------------
    X_scaled = pd.DataFrame(
        scaler.transform(X),
        columns=feature_columns
    )

    # -------------------------
    # BEFORE METRICS
    # -------------------------
    before_packet_rate = float(df["Flow Packets/s"].mean())
    before_throughput = float(df["Flow Bytes/s"].mean())
    before_latency = float(df["Flow Duration"].mean())

    # -------------------------
    # PREDICTION
    # -------------------------
    predictions = model.predict(X_scaled)
    probabilities = model.predict_proba(X_scaled)

    final_encoded = int(pd.Series(predictions).mode()[0])
    print("Encoded:", final_encoded)
    print("Decoded:", encoder.inverse_transform([final_encoded]))
    attack_type = encoder.inverse_transform([final_encoded])[0]

    confidence = float(round(np.mean(np.max(probabilities, axis=1)) * 100, 2))

    # -------------------------
    # ATTACK DISTRIBUTION
    # -------------------------
    distribution_encoded = pd.Series(predictions).value_counts(normalize=True)
    distribution = {}

    for encoded, percentage in distribution_encoded.items():
        encoded = int(encoded)
        class_name = encoder.inverse_transform([int(encoded)])[0]
        distribution[str(class_name)] = float(round(percentage * 100, 2))

    # -------------------------
    # AFTER MITIGATION
    # -------------------------
    if attack_type == "DDoS":
        after_packet_rate = before_packet_rate * 0.4
        after_throughput = before_throughput * 0.4
        after_latency = before_latency * 0.75

    elif attack_type == "PortScan":
        after_packet_rate = before_packet_rate * 0.6
        after_throughput = before_throughput * 0.7
        after_latency = before_latency * 0.85

    elif attack_type == "BruteForce":
        after_packet_rate = before_packet_rate * 0.7
        after_throughput = before_throughput * 0.8
        after_latency = before_latency * 0.9

    elif attack_type == "Web Attack":
        after_packet_rate = before_packet_rate * 0.65
        after_throughput = before_throughput * 0.75
        after_latency = before_latency * 0.85

    else:  # BENIGN
        after_packet_rate = before_packet_rate
        after_throughput = before_throughput
        after_latency = before_latency

    # -------------------------
    # IMPROVEMENT
    # -------------------------
    improvement = {
        "packet_rate_reduction": float(round(
            ((before_packet_rate - after_packet_rate) / before_packet_rate) * 100, 2
        )) if before_packet_rate != 0 else 0.0,

        "throughput_reduction": float(round(
            ((before_throughput - after_throughput) / before_throughput) * 100, 2
        )) if before_throughput != 0 else 0.0,

        "latency_change": float(round(
            ((before_latency - after_latency) / before_latency) * 100, 2
        )) if before_latency != 0 else 0.0
    }

    # -------------------------
    # MAPPINGS
    # -------------------------
    mitigation_map = {
        "BENIGN": "No mitigation required. Traffic is normal.",
        "DDoS": "Apply rate limiting and traffic filtering to reduce flooding.",
        "PortScan": "Block scanning IP addresses and enable firewall filtering.",
        "BruteForce": "Enable account lockout policies and strengthen authentication.",
        "Web Attack": "Deploy Web Application Firewall (WAF) and input validation."
    }

    severity_map = {
        "BENIGN": "Low",
        "BruteForce": "Medium",
        "PortScan": "Medium",
        "DDoS": "High",
        "Web Attack": "High"
    }

    cause_map = {
        "BENIGN": "Traffic behavior is normal.",
        "DDoS": "High traffic volume indicates flooding attack.",
        "PortScan": "Sequential scanning behavior detected.",
        "BruteForce": "Repeated login attempts detected.",
        "Web Attack": "Suspicious web activity detected."
    }

    # -------------------------
    # FINAL OUTPUT
    # -------------------------
    return {
    "traffic_status": str(attack_type),
    "confidence_score": float(confidence),

    "attack_distribution": {
        str(k): float(v) for k, v in distribution.items()
    },

    "severity_level": str(severity_map.get(attack_type, "Unknown")),
    "root_cause": str(cause_map.get(attack_type, "Unknown")),
    "recommended_mitigation": str(mitigation_map.get(attack_type, "None")),

    "before_metrics": {
        "packet_rate": float(before_packet_rate),
        "throughput": float(before_throughput),
        "latency": float(before_latency)
    },

    "after_metrics": {
        "packet_rate": float(after_packet_rate),
        "throughput": float(after_throughput),
        "latency": float(after_latency)
    },

    "improvement": {
        "packet_rate_reduction": float(improvement["packet_rate_reduction"]),
        "throughput_reduction": float(improvement["throughput_reduction"]),
        "latency_change": float(improvement["latency_change"])
    }
}
    