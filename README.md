# Sleeper MCP 🏀

Ask Claude about your Sleeper Fantasy Basketball League: rosters, recent form, who's hot or cold, and trade ideas

<img width="750" height="726" alt="Screenshot 2026-11-29 at 9 17 39 PM" src="https://github.com/user-attachments/assets/f8e50d7e-6d1d-4d63-b29f-b7b74b0ae634" />

## What it does

This is an MCP server that connects Claude to your Sleeper NBA league. It pulls rosters, scoring settings, and box scores, runs basic statistical checks, and lets you ask Claude questions in plain English. 

Tools included in the MCP framework are 
- last_n_games
- get_season_games
- recent_trend
- my_roster
- league_rosters
  
## How it works

- config.py keeps user specific details such as their username and fantasy league ID
- sleeper.py reads all the relevant league info using the Sleeper API, giving us information about rosters, lineups, and scoring settings
- nba.py uses the NBA API to get relevant box score and game info for players
- stats.py contains the methods necessary for data analysis such as a basic z-score check to see how unusual a player's recent average is to their historical games, or a CUSUM test to see if a player's average has gradually shifted and when
- analysis.py combines league specific info from sleeper.py, the box scores from nba.py, and the 
methods in stats.py to answer questions fantasy managers may have about their league.
- scoring.py contains the code to compute fantasy scores based on real world box scores
- names.py is a data cleaning file that standardizes the names of all players into lowercase, simultaneously removing hyphens or special characters
- server.py program hosts the FastMCP framework that wraps tools written in analysis.py into a format usable by Claude.

## Setup


## Example Questions

Shai's latest 10 fantasy scores this season

<img width="705" height="517" alt="Screenshot 2026-11-29 at 10 06 41 PM" src="https://github.com/user-attachments/assets/eb9162c0-0f3b-4a72-bc13-108b83d6ce97" />

Who on my roster is currently running hot that I should try to sell high on?

<img width="695" height="741" alt="Screenshot 2026-11-29 at 9 59 52 PM" src="https://github.com/user-attachments/assets/0cf8a047-957d-461c-8777-bcd93c877aef" />

Has KD been performing worse in the last 5 games compared to previous games?

<img width="621" height="555" alt="Screenshot 2026-11-29 at 10 00 35 PM" src="https://github.com/user-attachments/assets/73efe6a5-c15f-45fd-8ac1-9ffa9ffc41e0" />






## Limitations

Some games may report fantasy scores that are slightly off due to technical fouls and flagrant fouls which are not reported in the NBA API.

Occasionally, Sleeper's reported box scores may differ from box scores reported from other sources such as the NBA API or ESPN (Anthony Davis on October 24th this year; Sleeper reports that he had 4 assists, while both the NBA API and ESPN report 5)

## Future Improvements

Add relevant technical/flagrant foul box score data

Include draft and weekly matchup information

Write more trade related tools in analysis.py. Right now, our framework does not fully understand how to value players under the Sleeper lock in format (each player counts one locked game per week), especially in 2 for 1 trades (having 1 good player is generally better in this format than having two mid tier players)

<img width="693" height="718" alt="Screenshot 2026-11-29 at 10 01 48 PM" src="https://github.com/user-attachments/assets/016bede7-6097-4b57-be77-c71e87ec4ada" />

