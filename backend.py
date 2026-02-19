import pandas as pd
import numpy as np
from datetime import datetime
from sklearn.ensemble import IsolationForest
from database import connect

def generate_data(rows=300):
    np.random.seed()
    data = pd.DataFrame({
        "timestamp": pd.date_range(end=datetime.now(), periods=rows, freq="min"),
        "bandwidth": np.random.normal(100, 20, rows),
        "latency": np.random.normal(20, 5, rows),
        "packet_loss": np.random.normal(1, 0.5, rows),
        "throughput": np.random.normal(200, 50, rows)
    })

    anomaly_indices = np.random.choice(rows, 15)
    data.loc[anomaly_indices, "bandwidth"] *= 3
    data.loc[anomaly_indices, "latency"] *= 4

    return data

def detect_anomalies(data):
    features = data[["bandwidth", "latency", "packet_loss", "throughput"]]
    model = IsolationForest(contamination=0.05)
    data["anomaly"] = model.fit_predict(features)
    data["anomaly_label"] = data["anomaly"].map({1: "Normal", -1: "Anomaly"})
    return data

def save_to_db(data):
    conn = connect()
    c = conn.cursor()

    for _, row in data.iterrows():
        c.execute("""
        INSERT INTO traffic_logs (timestamp, bandwidth, latency, packet_loss, throughput, anomaly)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            str(row["timestamp"]),
            row["bandwidth"],
            row["latency"],
            row["packet_loss"],
            row["throughput"],
            row["anomaly_label"]
        ))

    conn.commit()
    conn.close()
