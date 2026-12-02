import csv
from datetime import datetime, timezone
from pathlib import Path


def export_players(players):
    if not players:
        return None
    directory = Path(__file__).resolve().parent / "data"
    directory.mkdir(exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S_%f")
    path = directory / f"players_{timestamp}.csv"
    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=players[0].keys())
        writer.writeheader()
        writer.writerows(players)
    return path
