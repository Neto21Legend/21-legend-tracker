import time
from datetime import datetime

import requests

from api import get_clan, get_battlelog
from analytics import TZ, calculate_tilt, filter_today, rank_players
from main import CLAN_TAG


def main():
    try:
        clan = get_clan(CLAN_TAG)
    except (requests.RequestException, RuntimeError) as error:
        print(f"No se pudo consultar el clan: {error}")
        return 1

    members = clan["memberList"]
    players = []
    today = datetime.now(TZ).date()
    print(f"\n21 LEGEND - DAILY TILT AWARDS | {today} (Tijuana)")
    print(f"Members: {len(members)}")
    print("\nFETCHING BATTLE LOGS...\n")

    for index, member in enumerate(members, start=1):
        try:
            battles = filter_today(get_battlelog(member["tag"]), today)
            losses, streak = calculate_tilt(battles)
            players.append({
                "name": member["name"],
                "tag": member["tag"],
                "battles": len(battles),
                "losses": losses,
                "losing_streak": streak,
            })
            print(f"[{index}/{len(members)}] {member['name']} - OK")
        except (requests.RequestException, KeyError, ValueError, IndexError, TypeError) as error:
            print(f"{member['name']} - ERROR: {error}")
        time.sleep(0.3)

    for title, metric, unit in (
        ("EL MAS TILTEADO DEL DIA", "losses", "derrotas"),
        ("TILT INFERNAL", "losing_streak", "derrotas seguidas"),
        ("EL MAS VICIADO DEL DIA", "battles", "partidas"),
    ):
        print(f"\n21 LEGEND - {title}\n")
        ranking = [p for p in rank_players(players, metric) if p[metric] > 0]
        for position, player in enumerate(ranking, start=1):
            print(f"{position:02}. {player['name']:25} {player[metric]} {unit}")
        if not ranking:
            print("Sin resultados registrados.")

    print(f"\nPlayers loaded: {len(players)}/{len(members)}")
    if len(players) != len(members):
        print("Ranking parcial: faltan jugadores.")
    print("Stats limited to the latest 25 battles per player.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
