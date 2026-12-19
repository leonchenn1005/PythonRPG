import os

LEADERBOARD_FILE = "leaderboard.csv"

def save_score(name, role, wins):
    with open(LEADERBOARD_FILE, "a") as outfile:
        outfile.write(f"{name},{role},{wins}\n")

def load_leaderboard():
    if not os.path.exists(LEADERBOARD_FILE):
        return []

    records = []
    with open(LEADERBOARD_FILE, "r") as infile:
        for line in infile:
            parts = line.strip().split(",")
            if len(parts) == 3:
                name, role, wins = parts
                records.append((name, role, int(wins)))

    # Sort by number of wins (highest first)
    records.sort(key=lambda record: record[2], reverse=True)
    return records

def display_leaderboard():
    records = load_leaderboard()
    print("\n--- HALL OF HEROES (TOP 5) ---")
    if not records:
        print("No battles recorded yet. Be the first!")
        return

    for rank, (name, role, wins) in enumerate(records[:5], start=1):
        print(f"{rank}. {name} ({role}) - {wins} win(s)")