# tennistime
 
Get tennis players' matches, with their age and the age of their opponent.
Includes options for tabular data and scatterplots. Data sourced from
[tennisabstract.com](https://www.tennisabstract.com); graphics inspired by the
New York Times.
 
## Dependencies
 
- Python 3.10 or newer
- [pandas](https://pandas.pydata.org)
- [matplotlib](https://matplotlib.org)
 
pandas and matplotlib are installed automatically with the package.
 
## Install
 
```bash
conda create -n tennistime python=3.10 -y
conda activate tennistime
pip install git+https://github.com/var-v/hw03.git
```
 
To check that it worked:
 
```bash
python -c "import tennistime as tt; print(tt.fetch_career('serena williams').head())"
```
 
This should print the first five of Serena Williams's matches.
 
## Use
 
```python
import tennistime as tt
 
serena = tt.fetch_career("serena williams")
tt.plot_age_gap(serena)
```
 
## Functions
 
### fetch_career()
 
- `fetch_career(player_name)` takes a player's name as a string. It can be
  written as `"serena williams"`, `"Serena Williams"` or `"SerenaWilliams"`.
- It returns a pandas DataFrame with one row per match: the date, the result
  (`W` or `L`), the opponent, both players' ages and the age difference.
- If the player isn't on Tennis Abstract, it raises a `ValueError`.
 
### plot_age_gap()
 
- `plot_age_gap(player_data)` makes an
  [NYT-style graph](https://www.nytimes.com/interactive/2022/08/28/sports/tennis/serena-age-opponents.html)
  of any player's matches.
- `player_data` is the DataFrame returned by `fetch_career`.
- The x-axis is the player's age, the y-axis is the age difference with each
  opponent, and the dots are blue for wins and purple for losses.
 
## Data
 
- The data comes from two Tennis Abstract files per player: the career file
  (`PlayerNameCareer.js`) for the matches, and the player file
  (`PlayerName.js`) for the player's birth date and full name.
- Ages are computed as (match date − birth date) in days ÷ 365.25.
 
## Project structure
 
```
hw03/
├── README.md               # this file
├── pyproject.toml          # package name, version and dependencies
├── environment.yml         # conda environment for development
├── ai-documentation.txt    # AI use log
├── src/
│   └── tennistime/
│       └── __init__.py     # the package: fetch_career, plot_age_gap and helpers
└── tests/
    └── test_tennistime.py  # tests on sample data (no internet needed)
```


## About
 
The tennisabstract website has been updated during the past few months! It was a challenge to figure out how to download the data: the PlayerNameCareer.js files have each opponent's birthdate or age, but not the player's own age or birthdate. The player's birthdate is in a separate file, PlayerName.js, so two datasets had to be put together. I am pretty surprised at how his website is set up.

Originally, I had wanted to chain the functions or make it more user-friendly, so that you could just run tt.plot_age_gap("Serena Williams"), for example. I had thought about using classes and things like that to link the functions, but I like how this turned out much simpler.
 
 ## Sources
 
- Dominguez, L., & Ziegler, S. (2022, August 28). *Serena Williams Dominated
  Her Generation, Then the Next One, Too*. The New York Times.
  <https://www.nytimes.com/interactive/2022/08/28/sports/tennis/serena-age-opponents.html>
- Tennis Abstract. Player career match data (`jsmatches/PlayerNameCareer.js`)
  and player information (`jsmatches/PlayerName.js`). Retrieved December 2026.
  <https://www.tennisabstract.com>

 ## AI Use
 
Claude Opus 5.5 was used for help with coding and project setup; please see
attached log, "ai-documentation.txt."
 
 ## License
 
The code is released under the MIT License (see `LICENSE`). The match data is
downloaded from Tennis Abstract and is not covered by this license. The graph's
design follows the New York Times graph cited in Sources; no New York Times
content is included in this repository.