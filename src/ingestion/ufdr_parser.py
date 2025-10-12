import json
import os
import pandas as pd

def parse_ufdr(file_path: str, output_csv: str = "data/ufdr_data.csv"):
    """
    Parse a UFDR JSON file and save it as CSV for pandas processing.
    """
    if not os.path.exists(file_path):
        return {"error": "File not found"}

    with open(file_path, "r") as f:
        data = json.load(f)

    # Flatten chats, calls, and files separately and save as CSV
    os.makedirs(os.path.dirname(output_csv), exist_ok=True)

    if "chats" in data:
        chats_df = pd.DataFrame(data["chats"])
        chats_df.to_csv("data/chats.csv", index=False)

    if "calls" in data:
        calls_df = pd.DataFrame(data["calls"])
        calls_df.to_csv("data/calls.csv", index=False)

    if "files" in data:
        files_df = pd.DataFrame(data["files"])
        files_df.to_csv("data/files.csv", index=False)

    return {"message": "UFDR data saved to CSV", "files": ["data/chats.csv", "data/calls.csv", "data/files.csv"]}
