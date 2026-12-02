from datetime import datetime, timezone
from zoneinfo import ZoneInfo

TZ = ZoneInfo("America/Tijuana")


def calculate_win_rate(wins, losses):
    total = wins + losses
    return wins / total * 100 if total else 0.0


def extract_player_stats(player):
    return {
        "name": player["name"],
        "tag": player["tag"],
        "wins": player["wins"],
        "losses": player["losses"],
        "battles": player["battleCount"],
        "win_rate": calculate_win_rate(player["wins"], player["losses"]),
        "trophies": player["trophies"],
        "three_crown_wins": player["threeCrownWins"],
    }


def rank_players(players, metric):
    return sorted(players, key=lambda player: player[metric], reverse=True)


def rank_by_battles(players):
    return rank_players(players, "battles")


def filter_today(battlelog, today=None):
    if today is None:
        today = datetime.now(TZ).date()
    battles = sorted(battlelog, key=lambda battle: battle["battleTime"])[-25:]
    return [
        battle for battle in battles
        if datetime.strptime(battle["battleTime"], "%Y%m%dT%H%M%S.%fZ")
        .replace(tzinfo=timezone.utc).astimezone(TZ).date() == today
    ]


def calculate_tilt(battles):
    losses = streak = max_streak = 0
    for battle in battles:
        my_crowns = battle["team"][0].get("crowns")
        enemy_crowns = battle["opponent"][0].get("crowns")
        if my_crowns is not None and enemy_crowns is not None and my_crowns < enemy_crowns:
            losses += 1
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 0
    return losses, max_streak
