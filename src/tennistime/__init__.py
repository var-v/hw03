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
    """Get a player's career matches from Tennis Abstract.

    Parameters
    ----------
    player_name : str
        For example "serena williams" or "SerenaWilliams".

    Returns
    -------
    pandas.DataFrame
        One row per match, with the player's age, the opponent's age,
        the age difference and the result ("W" or "L").
    """
    slug = _make_slug(player_name)
    player_text = _download(URL + slug + ".js", player_name)
    _check_career_file(player_text, player_name)
    career_text = _download(URL + slug + "Career.js", player_name)
    birth_date = _find_birth_date(player_text)
    data = _build_table(_parse_js_array(career_text), birth_date)
    data["player"] = _find_full_name(player_text)
    return data


def _style_axes(ax, name, ages):
    """Gridlines, ages along the top and y labels like the NYT chart."""
    first_age = int(ages.min()) - int(ages.min()) % 2
    ax.set_xticks(range(first_age, int(ages.max()) + 2, 2))
    labels = ["\u221220", "\u221210", "Same age", "+10", "+20 years"]
    ax.set_yticks([-20, -10, 0, 10, 20], labels)
    ax.xaxis.tick_top()
    ax.xaxis.set_label_position("top")
    ax.set_xlabel(f"{name}'s age", loc="left", color="#555555")
    ax.grid(color="#e5e5e5")
    ax.axhline(0, color="#888888", linewidth=1)
    ax.tick_params(length=0, colors="#555555")
    for side in ["top", "right", "bottom", "left"]:
        ax.spines[side].set_visible(False)


def _label_sides(ax):
    """Write 'Older than opponent' and 'Younger than opponent' beside the y-axis."""
    ax.text(-0.075, 0.82, "Older than\nopponent", transform=ax.transAxes,
            ha="right", va="center", color="#555555")
    ax.text(-0.075, 0.12, "Younger than\nopponent", transform=ax.transAxes,
            ha="right", va="center", color="#555555")


def plot_age_gap(player_data):
    """Make an NYT-style graph of a player's matches.

    Parameters
    ----------
    player_data : pandas.DataFrame
        The data frame from fetch_career.

    Returns
    -------
    matplotlib.figure.Figure
        Player's age vs. age difference, blue for wins, purple for losses.
    """
    name = player_data["player"][0]
    ages = player_data["player_age"]
    wins = player_data[player_data["result"] == "W"]
    losses = player_data[player_data["result"] == "L"]
    fig, ax = plt.subplots(figsize=(10, 6.5))
    ax.set_axisbelow(True)
    ax.scatter(wins["player_age"], wins["age_difference"],
               s=24, color="#4FB6E3", alpha=0.85, linewidths=0, label="Match won")
    ax.scatter(losses["player_age"], losses["age_difference"],
               s=24, color="#7B2D8E", alpha=0.85, linewidths=0, label="Match lost")
    _style_axes(ax, name.split()[-1], ages)
    _label_sides(ax)
    title = f"{name}'s Professional Matches, Age {int(ages.min())} to {int(ages.max())}"
    ax.set_title(title, fontsize=15, fontweight="bold", pad=62)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.09), ncol=2,
              frameon=False, handletextpad=0.1, fontsize=12, markerscale=1.6)
    fig.text(0.5, 0.02, "Source: Tennis Abstract", ha="center", color="#888888")
    fig.subplots_adjust(left=0.16, right=0.97, top=0.78, bottom=0.08)
    return fig
