# Sleeper MCP 🏀

Ask Claude about your Sleeper Fantasy Basketball League: rosters, recent form, who's hot or cold, and trade ideas.

<img width="750" height="726" alt="Screenshot 2026-11-29 at 9 17 39 PM" src="https://github.com/user-attachments/assets/f8e50d7e-6d1d-4d63-b29f-b7b74b0ae634" />

## What it does

This is an MCP server that connects Claude to your Sleeper NBA league. It pulls rosters, scoring settings, and box scores, runs basic statistical checks, and lets you ask Claude questions in plain English. 

Tools included in the MCP framework are 
- last_n_games
- get_season_games
- recent_trend
- my_roster
- league_rosters
  
## Project Structure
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
└── LICENSE
```

## Design Decisions

- Only one file calls each API. sleeper.py and nba.py are the only files that use external API calls. If the API ever breaks, I only need to fix one file rather than a series of files if each file separately calls the API
- scoring.py and stats.py are pure math modules, taking numbers in and out. They know nothing about what kinds of data I will be using them for. This makes it easy to verify whether the statistical methods are correct (I can test z-scores on arbitrary lists of numbers)
- analysis.py is the central component that combines functions from all different files. Separating analysis.py from any of the individual components keeps the chain of dependencies one way. sleeper.py and nba.py shouldn't have to know that my project requires the other. This reduces the chance of circular imports happening among files.
- server.py is deliberately thin with detailed doc-strings so that Claude knows when to call each tool. All the logic stays in analysis.py, so that tool descriptions can be reworded without changing the math


## Setup

The prerequisites for the setup are Python 3.10 or higher, Git, and Claude Desktop. Tested on macOS

### MacOS

1. Clone a copy of this repo. You can do this by running 

```bash
git clone https://github.com/lucaslisj/sleeper-mcp.git
cd sleeper-mcp
```


2. Get league ID from the sleeper app (hidden in the screenshot for the sake of privacy)

<img width="320" height="690" alt="e672e00eb9cfd3526d88e634ad104a76" src="https://github.com/user-attachments/assets/a6551ac5-ea38-4beb-a5f0-96dbfcb31f2f" />
<img width="320" height="690" alt="ae846aa1e0f00c726266d419ffa0c5ee" src="https://github.com/user-attachments/assets/7419451a-6daf-4224-95a2-2cc6c05e0b9a" />
<img width="320" height="690" alt="f3b88c340fc10b5a2587f11059887714" src="https://github.com/user-attachments/assets/c76ea7ba-023e-477d-a48b-32c1bc7eae1e" />

3. Visit https://api.sleeper.app/v1/league/{your_league_id}/users (be sure to replace {your_league_id} with the league id). Then, find your display name in the list, and copy the corresponding user_id

4. Run 

```bash
cp config.example.py config.py
```
Then, in config.py, replace the placeholder values (league ID, user ID, username). Make sure to keep the quotation marks. 

5. In terminal, run 

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Then, run
```bash
which python
```
followed by
```bash
pwd
```

These outputs will be important for next step where we configure the MCP. The virtual environment (venv) must be active when running which python

6. In Claude Desktop, go to settings -> desktop app -> extensions, and then select the "manage" option

<img width="600" height="487" alt="Screenshot 2026-11-30 at 3 16 19 PM" src="https://github.com/user-attachments/assets/e1813779-f07a-445e-9d10-85287cba22a9" />

Then select "edit config" under local MCP servers. Open the claude_desktop_config.json file, 

<img width="600" height="487" alt="Screenshot 2026-11-30 at 3 17 37 PM" src="https://github.com/user-attachments/assets/c11bb6a1-1a6f-4287-a425-13d62bd888ee" />

If the file already has content, add the "mcpServers" block inside the existing outer { }, with a comma separating it from its neighbors. If this is your first custom MCP configuration, paste in 


```json
{
  "mcpServers": {
    "sleeper-nba": {
      "command": "<output of which python>",
      "args": ["<output of pwd>/server.py"]
    }
  }
}
```

 If you already have other MCP servers, add this into the existing "mcpServers": {...} block with a comma after the previous server. 

```json
"sleeper-nba": {
      "command": "<output of which python>",
      "args": [
        "<output of pwd>/server.py"
      ]
    }
```
It should look something like this

<img width="550" height="166" alt="Screenshot 2026-11-30 at 4 49 24 PM" src="https://github.com/user-attachments/assets/1ad88673-c919-47fa-be5e-9557a4804abe" />


7. Save and then fully quit out of Claude (cmd Q). Open a new chat and test by asking "who's on my roster?"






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

- Baselines use only this season's games, so samples are small early in the year.
  
## Future Improvements

- Add relevant technical/flagrant foul box score data

- Include draft and weekly matchup information

- Include support for data from previous years

- Write more trade related tools in analysis.py. Right now, the framework does not fully understand how to value players under the Sleeper lock in format (each player counts one locked game per week), especially in 2 for 1 trades (having 1 good player is generally better in this format than having two mid tier players). An example of a lopsided trade recommendation is included below:

<img width="693" height="718" alt="Screenshot 2026-11-29 at 10 01 48 PM" src="https://github.com/user-attachments/assets/016bede7-6097-4b57-be77-c71e87ec4ada" />

