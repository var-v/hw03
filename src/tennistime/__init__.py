import json
import re
import urllib.request
from urllib.error import HTTPError

import matplotlib.pyplot as plt
import pandas as pd

URL = "https://www.tennisabstract.com/jsmatches/"


def _parse_js_array(text):
    """Turn the list in a career file into a Python list of matches."""
    start = text.index("[")
    end = text.rindex("]") + 1
    return json.loads(text[start:end])


def _make_slug(player_name):
    """Turn 'serena williams' into 'SerenaWilliams'."""
    words = player_name.split()
    if len(words) == 1:
        return words[0]
    slug = ""
    for word in words:
        slug = slug + word.capitalize()
    return slug


def _download(url, player_name):
    """Download a file as text. Clear error if the player doesn't exist."""
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        return urllib.request.urlopen(request).read().decode("utf-8")
    except HTTPError as error:
        if error.code == 404:
            raise ValueError(f"No player named '{player_name}' on Tennis Abstract.")
        raise


def _to_date(text):
    """Turn '19810926' into a date."""
    return pd.to_datetime(text, format="%Y%m%d")


def _years_between(start, end):
    """Number of years from one date to another, like 14.09."""
    return (end - start).days / 365.25


def _find_birth_date(player_text):
    """Find 'var dob = 19810926;' in a player file and return the date."""
    match = re.search(r"var dob\s*=\s*(\d{8})", player_text)
    return _to_date(match.group(1))


def _find_full_name(player_text):
    """Find "var fullname = 'Serena Williams';" in a player file."""
    match = re.search(r"var fullname\s*=\s*'([^']*)'", player_text)
    return match.group(1)


def _opponent_age(match_date, value):
    """The value is an age like '22.26' or a birth date like '19770119'."""
    if value == "":
        return None
    if len(value) == 8 and value.isdigit():
        return _years_between(_to_date(value), match_date)
    return float(value)


def _check_career_file(player_text, player_name):
    """Stop if the player has no career file."""
    if re.search(r"var careerjs\s*=\s*0", player_text):
        raise ValueError(f"Tennis Abstract has no career file for '{player_name}'.")


def _build_table(rows, birth_date):
    """Make a data frame with one row per match."""
    table = []
    for row in rows:
        match_date = _to_date(row[0])
        table.append({
            "match_date": match_date,
            "result": row[4],
            "opponent": row[11],
            "player_age": _years_between(birth_date, match_date),
            "opponent_age": _opponent_age(match_date, row[16]),
        })
    data = pd.DataFrame(table)
    data["age_difference"] = data["player_age"] - data["opponent_age"]
    return data


def fetch_career(player_name):
    """Get a player's career matches with ages and age difference."""
    slug = _make_slug(player_name)
    player_text = _download(URL + slug + ".js", player_name)
    _check_career_file(player_text, player_name)
    career_text = _download(URL + slug + "Career.js", player_name)
    birth_date = _find_birth_date(player_text)
    data = _build_table(_parse_js_array(career_text), birth_date)
    data["player"] = _find_full_name(player_text)
    return data


def plot_age_gap(player_data):
    """Scatterplot of player's age vs. age difference, colored by win/loss."""
    wins = player_data[player_data["result"] == "W"]
    losses = player_data[player_data["result"] == "L"]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(wins["player_age"], wins["age_difference"],
               s=14, color="#3a9fd6", label="Won")
    ax.scatter(losses["player_age"], losses["age_difference"],
               s=14, color="#7b2d8e", label="Lost")
    ax.axhline(0, color="gray")
    ax.set_xlabel("Player's age")
    ax.set_ylabel("Age difference (player - opponent)")
    ax.legend()
    name = player_data["player"][0]
    youngest = int(player_data["player_age"].min())
    oldest = int(player_data["player_age"].max())
    ax.set_title(f"{name}'s Professional Matches, Age {youngest} to {oldest}")
    return fig
