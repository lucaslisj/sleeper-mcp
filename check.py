from nba import get_player_season_log, game_to_stat_line
from scoring import calc_fantasy_points

scoring = {
    "pts": 1.0, "reb": 1.0, "ast": 1.0, "stl": 2.0, "blk": 2.0, "to": -1.0,
    "dd": 2.0, "td": 1.0, "bonus_pt_40p": 2.0, "bonus_pt_50p": 2.0,
}

if __name__ == "__main__":
    games = get_player_season_log("203076").to_dict("records")
    for game in games[::-1]:        # oldest first; remove [::-1] for newest first
        stat_line = game_to_stat_line(game)
        print(game["GAME_DATE"], game["MATCHUP"], calc_fantasy_points(stat_line, scoring))