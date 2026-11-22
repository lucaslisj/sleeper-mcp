"""this program contains the portion of the code that acccesses the NBA API for box scores and player data which 
sleeper unfortunately doesn't provide in their sleeper API"""

from nba_api.stats.endpoints import playergamelog
from nba_api.stats.static import players
from names import normalize_name



STAT_MAP = {
    "PTS": "pts",
    "REB": "reb",
    "AST": "ast",
    "STL": "stl",
    "BLK": "blk",
    "TOV": "to",
    "FG3M": "tpm"
}
nba_players = players.get_players()
NAME_TO_ID = {normalize_name(p["full_name"]): p["id"] for p in nba_players if p["is_active"] == True}

def get_player_season_log(player_id):
    """inputs a numerical player ID and outputs a dataframe with the player's season's stats"""
    games = playergamelog.PlayerGameLog(player_id = player_id)
    return games.get_data_frames()[0]

def get_player_season_logs(player_ids):
    """inputs a list of player IDS and outputs a list of dataframes of those players' stats for this season.
    returns the games in order of newest first (at the top)"""
    data = []
    for player_id in player_ids:
        data.append(get_player_season_log(player_id))
    return data

def game_to_stat_line(game):
    """inputs one game and outputs a dictionary mapping each stat to the numerical stat output for that game 
    (eg # of points that game, # of steals,...)"""
    stats = {}
    for key, value in STAT_MAP.items():
        stats[value] = game[key]
    return stats

def get_player_id(player_name):
    """inputs a player name in text and returns their corresponding player ID to smoothly use the other functions
    if none match, return None"""
    return NAME_TO_ID.get(normalize_name(player_name),None)



if __name__ == "__main__":
    # print(get_player_season_log("1628983"))
    # print(get_player_season_logs(["1628983","203076"]))
    # print(game_to_stat_line(get_player_season_log("1628983").iloc[0]))
    # print(game_to_stat_line(get_player_season_log("1628983").iloc[-1]))
    # df = get_player_season_log("1628983")
    # opener = df.iloc[-1]
    # print(opener["GAME_DATE"], opener["MATCHUP"])
    # print(game_to_stat_line(opener))
    print(get_player_id("Anthony Davis"))
    print(nba_players[4000])


