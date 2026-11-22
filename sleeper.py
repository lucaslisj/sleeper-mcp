import requests
import json
import os
from config import USERNAME, USER_ID, LEAGUE_ID, SPORT, SEASON


def get_league_info(league_id):
    response = requests.get(f"https://api.sleeper.app/v1/league/{league_id}")
    return response.json()

def get_all_rosters(league_id):
    response = requests.get(f"https://api.sleeper.app/v1/league/{league_id}/rosters")
    return response.json()

def get_my_roster(league_id,my_id):
    rosters = get_all_rosters(league_id)
    for roster in rosters:
        if roster["owner_id"] == str(my_id):
            return roster
    return ("User not found in league")

def get_users(league_id):
    response = requests.get(f"https://api.sleeper.app/v1/league/{league_id}/users")
    return response.json()

def get_players(sport): 
    """use caching. if the data is already there, no need to call sleeper API again."""

    if os.path.exists("players_cache.json"):
        with open("players_cache.json", "r") as f:
            data = json.load(f)
            return data
    response = requests.get(f"https://api.sleeper.app/v1/players/{sport}?active=true")
    data = response.json()
    with open("players_cache.json","w") as f:
        json.dump(data, f)
    return data

def ids_to_names(id_list,players): 
    """input is a list of player ids, output is the list of player names"""
    names = []
    for player_id in id_list:
        if player_id not in players:
            names.append("not found")
        else:
            names.append(players[player_id]["full_name"])
    return names

def get_matchups(league_id, week):
    """return the list of matchups and scores for a week"""
    response = requests.get(f"https://api.sleeper.app/v1/league/{league_id}/matchups/{week}")
    return response.json()

# league info
league = get_league_info(LEAGUE_ID)
scoring = league["scoring_settings"]
settings = league["settings"]

# roster info
rosters = get_all_rosters(LEAGUE_ID)
my_roster = get_my_roster(LEAGUE_ID, USER_ID)

# general player info
players = get_players(SPORT)

if __name__ == "__main__":
    # print(json.dumps(get_matchups(LEAGUE_ID,1), indent = 2))
    # print(json.dumps(scoring, indent = 2))
    print(json.dumps(ids_to_names(my_roster["players"],players),indent = 2))




