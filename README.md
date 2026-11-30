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
```
sleeper-mcp/
├── server.py        # contains MCP tools exposed to Claude
├── analysis.py      # combines data sources into answers
├── stats.py         # z-score, CUSUM, shrinkage (pure math)
├── scoring.py       # fantasy score calculation
├── sleeper.py       # Sleeper API calls
├── nba.py           # NBA API calls
├── names.py         # name normalization
├── config.example.py # user specific details like username and fantasy league ID
├── requirements.txt 
├── images/          # README screenshots
└── LICENSE
```

## Setup


## Example Questions

Shai's latest 10 fantasy scores this season

<img width="705" height="517" alt="Screenshot 2026-11-29 at 10 06 41 PM" src="https://github.com/user-attachments/assets/eb9162c0-0f3b-4a72-bc13-108b83d6ce97" />

Who on my roster is currently running hot that I should try to sell high on?

<img width="695" height="741" alt="Screenshot 2026-11-29 at 9 59 52 PM" src="https://github.com/user-attachments/assets/0cf8a047-957d-461c-8777-bcd93c877aef" />

Has KD been performing worse in the last 5 games compared to previous games?

<img width="621" height="555" alt="Screenshot 2026-11-29 at 10 00 35 PM" src="https://github.com/user-attachments/assets/73efe6a5-c15f-45fd-8ac1-9ffa9ffc41e0" />






## Limitations

- Some games may report fantasy scores that are slightly off due to technical fouls and flagrant fouls which are not reported in the NBA API.

- Occasionally, Sleeper's reported box scores may differ from box scores reported from other sources such as the NBA API or ESPN (Anthony Davis on October 24th 2026 against the Bulls; Sleeper reports that he had 4 assists, while both the NBA API and ESPN report 5)

- Stats currently use this season only which is a small sample size as a benchmark

## Future Improvements

- Add relevant technical/flagrant foul box score data

- Include draft and weekly matchup information

- Include support for data from previous years

- Write more trade related tools in analysis.py. Right now, our framework does not fully understand how to value players under the Sleeper lock in format (each player counts one locked game per week), especially in 2 for 1 trades (having 1 good player is generally better in this format than having two mid tier players). An example of a lopsided trade recommendation is included below:

<img width="693" height="718" alt="Screenshot 2026-11-29 at 10 01 48 PM" src="https://github.com/user-attachments/assets/016bede7-6097-4b57-be77-c71e87ec4ada" />

