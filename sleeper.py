import requests
import json
import os
from config import USERNAME, USER_ID, LEAGUE_ID, SPORT, SEASON
from names import normalize_name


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
    return None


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

def get_my_roster_names(league_id, my_id):
    """given my league ID and my player ID, return a list of player names on my roster (not list of IDs)"""
    my_roster = get_my_roster(league_id, my_id)
    players = get_players(SPORT)
    if my_roster is None:
        return None
    return ids_to_names(my_roster["players"],players)

def get_all_roster_names(league_id):
    """given the league ID, return a dictionary with the keys being team names (not team ID) and 
    the values being a list of player names (not IDs)"""
    rosters = get_all_rosters(league_id)
    users = get_users(league_id)
    players = get_players(SPORT)

    # step 1: owner_id -> team name, built once from users
    team_names = {}
    for user in users:
        team_names[user["user_id"]] = user["metadata"].get("team_name", f"Team {user["display_name"]}")   # the team_name from metadata, or the display_name if there isn't one

    # step 2: one pass over the rosters
    table = {}
    for roster in rosters:
        team_name = team_names.get(roster["owner_id"], "Unowned")
        table[team_name] = ids_to_names(roster["players"] , players)   # which part of the roster?

    return table

def get_all_draft_info(league_ID):
    response = requests.get(f"https://api.sleeper.app/v1/league/{league_ID}/drafts")
    return response.json()

def get_specific_draft(draft_ID):
    response = requests.get(f"https://api.sleeper.app/v1/draft/{draft_ID}")
    return response.json()

def get_picks_in_draft(draft_ID):
    response = requests.get(f"https://api.sleeper.app/v1/draft/{draft_ID}/picks")
    return response.json()

if __name__ == "__main__":
    
    # league info
    league = get_league_info(LEAGUE_ID)
    scoring = league["scoring_settings"]
    settings = league["settings"]

    # roster info
    rosters = get_all_rosters(LEAGUE_ID)
    my_roster = get_my_roster(LEAGUE_ID, USER_ID)

    # general player info
    players = get_players(SPORT)

    # print(json.dumps(get_league_info(LEAGUE_ID), indent = 2))
    # print(json.dumps(get_users(LEAGUE_ID), indent = 2))
    # print(json.dumps(get_all_roster_names(LEAGUE_ID), indent = 2))
    # print(json.dumps(rosters,indent =2 ))
    # print(json.dumps(get_matchups(LEAGUE_ID,1), indent = 2))
    # print(json.dumps(scoring, indent = 2))
    # print(json.dumps(get_my_roster_names(LEAGUE_ID,USER_ID),indent = 2))
    print(json.dumps(get_all_draft_info(LEAGUE_ID), indent = 2))
    print(json.dumps(get_picks_in_draft(1347233785715920896), indent = 2))




