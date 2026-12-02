import time
import requests

from api import get_clan, get_player
from analytics import extract_player_stats, rank_players
from exporter import export_players

CLAN_TAG = "#GGLV2CL"


def main():
    try:
        clan = get_clan(CLAN_TAG)
    except (requests.RequestException, RuntimeError) as error:
        print(f"No se pudo consultar el clan: {error}")
        return 1

    members = clan["memberList"]
    players = []
    print(f"Clan: {clan['name']}")
    print(f"Members: {len(members)}")
    print(f"Clan score: {clan['clanScore']}")
    print("\nFETCHING PLAYER STATS...\n")

    for index, member in enumerate(members, start=1):
        try:
            stats = extract_player_stats(get_player(member["tag"]))
            players.append(stats)
            print(f"[{index}/{len(members)}] {stats['name']} - OK")
        except (requests.RequestException, KeyError, ValueError, TypeError) as error:
            print(f"Error: {member['name']} - {error}")
        time.sleep(0.3)

    print("\n21 LEGEND - WIN RATE RANKING\n")
    for position, player in enumerate(rank_players(players, "win_rate"), start=1):
        print(f"{position:02}. {player['name']:25} {player['win_rate']:.3f}%")

    print("\n21 LEGEND - BATTLES RANKING\n")
    for position, player in enumerate(rank_players(players, "battles"), start=1):
        print(f"{position:02}. {player['name']:25} {player['battles']:,}")

    print(f"\nPlayers loaded: {len(players)}/{len(members)}")
    if len(players) == len(members) and players:
        print(f"\nData saved: {export_players(players)}")
    else:
        print("\nIncomplete or empty snapshot. Data not saved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
