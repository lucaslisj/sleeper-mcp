"""Combines the data sources (NBA stats, scoring rules) into answers.
Imports flow one way: this file may import nba/scoring/config, never the reverse."""

from nba import get_player_id, get_player_season_log, game_to_stat_line
from sleeper import get_league_info
from config import LEAGUE_ID
from scoring import calc_fantasy_points
from stats import zscore, shrunk_baseline, cusum
import json

SCORING = get_league_info(LEAGUE_ID)["scoring_settings"]

def get_last_n_games(player_name, n=5):
    """Return a player's last n games this NBA season with fantasy points for each
    (newest first) and the average. Use for questions about recent form, e.g.
    "how has SGA scored lately". player_name is the full name. If the player isn't
    found or has no games yet, returns a dict with an "error" key."""
    player_id = get_player_id(player_name)
    if player_id is None:
        return {"error": f"no active player found named '{player_name}'"}

    log = get_player_season_log(player_id)
    if log.empty:
        return {"error": f"{player_name} has no games this season yet"}

    games = []
    for row in log.head(n).to_dict("records"):          # log is newest first
        stats = game_to_stat_line(row)
        games.append({
            "date": row["GAME_DATE"],
            "matchup": row["MATCHUP"],
            "stats": {k: int(v) for k, v in stats.items()},   # plain ints (JSON-safe)
            "fpts": float(calc_fantasy_points(stats, SCORING)),
        })

    average = sum(g["fpts"] for g in games) / len(games)
    return {"player": player_name, "games": games, "average": round(average, 1)}



if __name__ == "__main__":
    print(json.dumps(get_last_n_games("Shai Gilgeous-Alexander", 5),indent = 2))
