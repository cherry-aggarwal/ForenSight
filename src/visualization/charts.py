# import pandas as pd
# import matplotlib.pyplot as plt
# import os
# from pathlib import Path

# def generate_activity_chart():
#     """
#     Generate chart from local 'data/chats.csv'.
#     Shows number of messages per sender.
#     """
#     project_root = Path(__file__).resolve().parent.parent
#     csv_path = project_root / "data" / "chats.csv"

#     if not csv_path.exists():
#         return "File not found"

#     df = pd.read_csv(csv_path, quotechar='"')
#     counts = df['sender'].value_counts()

#     plt.figure(figsize=(6,4))
#     counts.plot(kind='bar')
#     plt.title("Messages per Sender")
#     plt.xlabel("Sender")
#     plt.ylabel("Number of Messages")

#     # Save chart to outputs folder
#     outputs_folder = project_root / "outputs"
#     os.makedirs(outputs_folder, exist_ok=True)
#     path = outputs_folder / "messages_chart.png"
#     plt.savefig(path)
#     plt.close()
#     return str(path)


import pandas as pd
import matplotlib.pyplot as plt
import os
from pathlib import Path

def generate_activity_charts():
    """
    Generalized function to generate activity charts for multiple UFDR CSV datasets.
    Detects dataset type and applies the correct visualization.
    """
    print("Generating activity charts...")
    project_root = Path(__file__).resolve().parent.parent.parent
    data_folder = project_root / "data"
    outputs_folder = project_root / "outputs"
    print(outputs_folder)
    os.makedirs(outputs_folder, exist_ok=True)

    results = {}

    for csv_file in data_folder.glob("*.csv"):
        df = pd.read_csv(csv_file, quotechar='"')
        dataset_name = csv_file.stem  # e.g. "chats", "calls"

        try:
            if dataset_name == "chats":
                # Messages per sender
                counts = df['sender'].value_counts()
                plt.figure(figsize=(6, 4))
                counts.plot(kind='bar')
                plt.title("Messages per Sender")
                plt.xlabel("Sender")
                plt.ylabel("Number of Messages")
                plt.tight_layout()       # Avoid cutoff

            elif dataset_name == "calls":
                # Calls per contact
                counts = df['caller'].astype(str).value_counts()  # Convert to string
                plt.figure(figsize=(8,4))
                counts.plot(kind='bar')
                plt.title("Calls per Caller")
                plt.xlabel("Caller")
                plt.ylabel("Number of Calls")
                # plt.xticks(rotation=45)  # Rotate for readability
                plt.tight_layout()       # Avoid cutoff 

            elif dataset_name == "browser_history":
                # Top visited domains
                df['domain'] = df['url'].str.extract(r'://([^/]+)/')
                counts = df['domain'].value_counts().head(10)
                plt.figure(figsize=(6, 4))
                counts.plot(kind='bar')
                plt.title("Top 10 Visited Domains")
                plt.xlabel("Domain")
                plt.ylabel("Visits")
                plt.tight_layout()       # Avoid cutoff

            elif dataset_name == "locations":
                # Activity over time
                df['timestamp'] = pd.to_datetime(df['timestamp'])
                counts = df['timestamp'].dt.date.value_counts().sort_index()
                plt.figure(figsize=(8, 4))
                counts.plot(kind='line', marker='o')
                plt.title("Location Records Over Time")
                plt.xlabel("Date")
                plt.ylabel("Records")
                plt.tight_layout()       # Avoid cutoff

            else:
                continue  # Skip unknown datasets for now

            print(f"Saving chart for {dataset_name}...")
            # Save chart
            dataset_output = outputs_folder / dataset_name
            os.makedirs(dataset_output, exist_ok=True)
            path = dataset_output / f"{dataset_name}_chart.png"
            plt.savefig(path)
            plt.close()

            results[dataset_name] = str(path)

        except Exception as e:
            results[dataset_name] = f"Error processing {dataset_name}: {e}"

    return results
