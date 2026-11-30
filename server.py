import os

# make the server always run from its own folder (sleeper.py uses relative paths)
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from fastmcp import FastMCP
from analysis import get_last_n_games, player_trend, get_season_fpts
from config import LEAGUE_ID, USER_ID
from sleeper import get_my_roster_names, get_all_roster_names

mcp = FastMCP("sleeper-nba")

@mcp.tool()
def last_n_games(player_name: str, n: int = 5) -> dict:
    """Return a dictionary containing a player's last n fantasy scores given their player name
    . An example question is "In the last 10 games how has Shai Gilgeous-Alexander performed in the
     fantasy league with the scoring settings?". The dict will also return an average in that period of
      games. The games come back with full detail such as the matchup, date, box scores, and fantasy points.
      If no player is found, return a dict in the format {"error": "no active player found named ..."}. """
    return get_last_n_games(player_name,n)

@mcp.tool()
def get_season_games(player_name: str) -> list | dict:
    """Return a list consisting of a player's fantasy scores this season. An example question is "What has Devin Booker's
    fantasy log been so far this season? I want a list of all scores he has dropped in this season." If the player is not found,
     return a dict in the format {"error": "no active player found named ..."} """
    return get_season_fpts(player_name)

@mcp.tool()
def my_roster() -> list | None:
    """Returns the players on my fantasy team in a list format. Will return the names of the players
    and not any type of ID used in sleeper api identification or NBA API identification. If no such player
    is found in the league, it will return None"""
    return get_my_roster_names(LEAGUE_ID,USER_ID)

@mcp.tool()
def league_rosters() -> dict:
    """Returns a dictionary with the keys of the dict representing the team name in sleeper and the value being a list of
    their current sleeper roster. Use this for questions about other teams, trades, or who has which player"""
    return get_all_roster_names(LEAGUE_ID)

@mcp.tool()
def recent_trend(player_name: str, n: int = 4) -> dict:
    """Returns a dictionary consisting of a player's recent general performance. n represents the number of games to consider
    and n defaults to the last 4 games if it is not specified. The dictionary will return a player profile consisting of
    the player's name, the number of games considered in the "recent window", the window and benchmark fantasy points mean 
    (where the benchmark consists of the games this season that aren't in the recent window), a z score comparing the mean
    score of the window to the mean score of the benchmark, and whether any significant shifts in the mean were detected
    after running a CUSUM test on the data. It only uses this season's data as both the benchmark and the recent window, and
    If there is no player under the name found or not enough games, it will either return a dictionary consisting of 
    {"error": "no active player named ... "} or if there is not enough games it will return a dictionary in the format
    {"error": only x games so far, need at least y for a trend}" (most likely only happens for early season analysis)

    Useful for questions such as "Is Kevin Durant hot or cold lately?" or "Should I buy low on Austin Reaves or has he just been
    genuinely bad this season"
    """
    return player_trend(player_name, n)

if __name__ == "__main__":
    mcp.run()