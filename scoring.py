"""this file contains the standard scoring algorithm for sleeper based formats
drawing from the usual scoring metrics (does not include efficiency based metrics
or offensive/defensive rebounding based metrics)"""

CATS = ["pts","reb","ast","stl","blk","to"]

def calc_fantasy_points(stat_line, scoring):
    """takes in a dictionary containg a player's stat line for a single game, 
    along with a dictionary mapping each stat to a corresponding fantasy weight and returns 
    a final fantasy score for the game
    """
    score = 0
    greaterthanten = 0
    for cat in CATS:
        if stat_line[cat] >= 10 and cat != "to":
            greaterthanten += 1
        score += stat_line[cat] * scoring[cat]

    if greaterthanten >= 2:
        score += scoring["dd"]

    if greaterthanten >= 3:
        score += scoring["td"]

    if stat_line["pts"] >= 40:
        score += scoring["bonus_pt_40p"]

    if stat_line["pts"] >= 50:
        score += scoring["bonus_pt_50p"]

    return score




if __name__ == "__main__":
    pass