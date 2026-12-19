# tennistime

Get tennis players' matches, with their age and the age of their opponent. Includes options for tabular data and scatterplots. Data sourced from [tennisabstract.com](https://www.tennisabstract.com); graphics inspired by the New York Times.

## fetch_career()

- `fetch_career(player_name)` takes a player's name as a string. It can be
  written as `"serena williams"`, `"Serena Williams"` or `"SerenaWilliams"`.
- It returns a pandas DataFrame with one row per match: the date, the result
  (`W` or `L`), the opponent, both players' ages and the age difference.
- If the player isn't on Tennis Abstract, it raises a `ValueError`.

## plot_age_gap()

- `plot_age_gap(player_data)` makes an
  [NYT-style graph](https://www.nytimes.com/interactive/2022/08/28/sports/tennis/serena-age-opponents.html)
  of any player's matches.
- `player_data` is the DataFrame returned by `fetch_career`.
- The x-axis is the player's age, the y-axis is the age difference with each
  opponent, and the dots are blue for wins and purple for losses.

## Install

```bash
pip install git+https://github.com/var-v/hw03.git
```

## Use

```python
import tennistime
serena = tennistime.fetch_career("serena williams")
tennistime.plot_age_gap(serena)
```


## Functions

- `fetch_career` accepts a player's name as `"serena williams"`,
  `"Serena Williams"` or `"SerenaWilliams"`. It returns a data frame with one
  row per match: `match_date`, `result` (`W` or `L`), `opponent`, `player_age`,
  `opponent_age`, `age_difference` (player − opponent) and `player`.
- `plot_age_gap` shows the player's age on the x-axis and the age difference on
  the y-axis. Each dot is a match, blue for won and purple for lost. The title
  gives the player's name and age range.

## Data

- The data comes from two Tennis Abstract files per player: the career file
  (`PlayerNameCareer.js`) for the matches, and the player file
  (`PlayerName.js`) for the player's birth date and full name.
- Ages are computed as (match date − birth date) in days ÷ 365.25.


## About

The tennisabstract website has been updated during the past few months! It was a challenge to figure out how to download the data, and I think that both player age and birthdate were recently taken out of the original-style PlayerName.js files. Opponent birthdate was still there. For this reason, two datasets had to be put together. 

## AI Use

Claude Opus 5.5 was used for help with coding and project setup; please see attached log, ai-documentation.txt.


## Sources

- Dominguez, L., & Ziegler, S. (2022, August 28). *Serena Williams Dominated
  Her Generation, Then the Next One, Too*. The New York Times.
  <https://www.nytimes.com/interactive/2022/08/28/sports/tennis/serena-age-opponents.html>
  The scatterplot in this package recreates this chart.
- Tennis Abstract. Player career match data (`jsmatches/PlayerNameCareer.js`)
  and player information (`jsmatches/PlayerName.js`). Retrieved December 2026.
  <https://www.tennisabstract.com>