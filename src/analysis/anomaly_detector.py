import pandas as pd
from pathlib import Path 

def detect_anomalies_chats(max_length: int = 10):
    """
    Simple rule-based anomaly detection on chat messages.
    Flags messages longer than `max_length` characters.
    Reads 'data/chats.csv' from project root.
    """
    # Resolve project root - go up one level from src/analysis to project root
    project_root = Path(__file__).resolve().parent.parent.parent
    csv_path = project_root / "data" / "chats.csv"

    if not csv_path.exists():
        return {"error": f"File not found: {csv_path}"}

    # Read CSV
    df = pd.read_csv(csv_path, quotechar='"')

    # Ensure expected column exists
    if "message_text" not in df.columns:
        return {"error": "Column 'message_text' not found in chats.csv"}

    # Compute message length
    df["length"] = df["message_text"].astype(str).str.len()

    # Detect anomalies
    anomalies = df[df["length"] > max_length]

    # Convert to JSON-safe dict
    anomalies_clean = anomalies.replace([pd.NA, pd.NaT, float("inf"), float("-inf")], None)

    return {
        "total_messages": int(len(df)),
        "anomalies_found": int(len(anomalies_clean)),
        "anomalies": anomalies_clean.to_dict(orient="records")
    }
