"""Combines the data sources (NBA stats, scoring rules) into answers.
Imports flow one way: this file may import nba/scoring/config, never the reverse."""

from nba import get_player_id, get_player_season_log, game_to_stat_line
from sleeper import get_league_info
from config import LEAGUE_ID
from scoring import calc_fantasy_points
from stats import zscore, shrunk_baseline, cusum
from statistics import mean, stdev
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

def get_season_fpts(player_name):
    """Returns a list of fantasy scores for a player in this season, oldest game first. otherwise return an error dict """
    result = get_last_n_games(player_name,82) # 82 games in a season so at most 82 games have been played this season
    if "error" in result:
        return result
    fpts = [game["fpts"] for game in result["games"]]
    return fpts[::-1]

def player_trend(player_name,n = 4):
    """Given a player name, return how their recent n games (defaulting to 4 games) are trending relative to their
    baseline. Statistical metrics such as z score and CUSUM will be used in this analysis"""

    profile = {}
    profile["player"] = player_name
    profile["window_games"] = n
    # assume the benchmark is their current season's performace just for now

    fpts = get_season_fpts(player_name)

    if isinstance(fpts, dict): # fpts will be a dictionary if there is an error
        return fpts                      # pass the error along
    if len(fpts) < n + 5:                # too little data
        return {"error": f"only {len(fpts)} games so far, need at least {n + 5} for a trend"}

    window = fpts[-n:]
    baseline = fpts[:-n]
    last_n_zscore = zscore(window, baseline)

    profile["window_mean"] = mean(window)
    profile["baseline_mean"] = mean(baseline)
    profile["z"] = last_n_zscore

    K = 0.5 * stdev(baseline)
    THRESHOLD = 4 * stdev(baseline)

    cusum_test = cusum(fpts, mean(baseline), K)
    if max(cusum_test[0]) >= THRESHOLD:
        profile["shift"] = "up"

    elif max(cusum_test[1]) >= THRESHOLD:
        profile["shift"] = "down"
    else:
        profile["shift"] = None

    return profile


if __name__ == "__main__":
    print(json.dumps(get_last_n_games("Shai Gilgeous-Alexander", 5),indent = 2))
    print(json.dumps(player_trend("Pascal Siakam",4), indent = 2))
