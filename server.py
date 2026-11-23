import os

# make the server always run from its own folder (sleeper.py uses relative paths)
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from fastmcp import FastMCP
from analysis import get_last_n_games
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
def my_roster() -> list:
    """Returns the players on my fantasy team in a list format. Will return the names of the players
    and not any type of ID used in sleeper api identification or NBA API identification. If no such player
    is found in the league, it will return None"""
    return get_my_roster_names(LEAGUE_ID,USER_ID)

@mcp.tool()
def league_rosters() -> dict:
    """Returns a dictionary with the keys of the dict representing the team name in sleeper and the value being a list of
    their current sleeper roster. Use this for questions about other teams, trades, or who has which player"""
    return get_all_roster_names(LEAGUE_ID)


if __name__ == "__main__":
    mcp.run()