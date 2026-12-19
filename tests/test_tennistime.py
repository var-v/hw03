import pandas as pd
import pytest

from tennistime import (
    _build_table,
    _check_career_file,
    _find_birth_date,
    _find_full_name,
    _make_slug,
    _parse_js_array,
    plot_age_gap,
)

female = '''var morematchmx = [["19951030", "Canadian Open", "Carpet", "W", "L", "", "", "WC", "Q1", "6-1 6-1", "3", "Anne Miller", "149", "7", "", "R", "19770119", "", "USA", "0", "", "", "", "", "", "", "1995-W-WT-CAN-02A-1995-013"],
  ["19970307", "Indian Wells", "Hard", "W", "L", "", "", "WC", "Q1", "6-4 6-0", "3", "Alexia Dechaume Balleret", "87", "", "", "R", "19700503", "", "FRA", "0", "", "", "", "", "", "", "1997-W-WT-USA-02A-1997-006"],
  ["19970804", "Manhattan Beach", "Hard", "W", "L", "", "", "WC", "Q3", "7-6 4-6 6-3", "3", "Magui Serna", "54", "6", "", "L", "19790301", "167", "ESP", "0", "", "", "", "", "", "", "1997-W-WT-USA-07A-1997-026"]];'''

male = '''var morematchmx = [["20010910", "Spain F10", "Hard", "S", "L", "", "", "WC", "R32", "2-6 7-5 6-2", "3", "Guillermo Platel", "731", "", "", "R", "22.264202601", "", "ESP", "0", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "2001-M-FU-ESP-10A-2001-002", "", "1", "1"],
  ["20010917", "Seville CH", "Clay", "C", "L", "", "", "WC", "R16", "3-6 6-1 6-3", "3", "Stefano Galvani", "161", "2", "", "R", "24.2902121834", "178", "ITA", "0", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "2", "", "", "", "2001-784-024", "", "2", "2"],
  ["20010917", "Seville CH", "Clay", "C", "W", "", "", "WC", "R32", "6-4 6-4", "3", "Israel Matos Gil", "751", "", "Q", "U", "18.7597535934", "", "ESP", "0", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "2001-784-015", "", "1", "1"]]'''


def test_parse_female():
    rows = _parse_js_array(female)
    assert len(rows) == 3
    assert len(rows[0]) == 27


def test_parse_male():
    rows = _parse_js_array(male)
    assert len(rows) == 3
    assert len(rows[0]) == 47


def test_make_slug():
    assert _make_slug("serena williams") == "SerenaWilliams"
    assert _make_slug("Serena Williams") == "SerenaWilliams"
    assert _make_slug("SerenaWilliams") == "SerenaWilliams"


def test_find_birth_date():
    assert _find_birth_date("var dob = 19810926;") == pd.Timestamp("1981-09-26")
    assert _find_birth_date("var dob=19860603;") == pd.Timestamp("1986-06-03")


def test_find_full_name():
    assert _find_full_name("var fullname = 'Serena Williams';") == "Serena Williams"
    assert _find_full_name("var fullname='Rafael Nadal';") == "Rafael Nadal"


def test_table_female():
    rows = _parse_js_array(female)
    data = _build_table(rows, pd.Timestamp("1981-09-26"))
    assert len(data) == 3
    assert round(data["player_age"][0], 2) == 14.09
    assert round(data["opponent_age"][0], 2) == 18.78


def test_table_male():
    rows = _parse_js_array(male)
    data = _build_table(rows, pd.Timestamp("1986-06-03"))
    assert round(data["opponent_age"][0], 2) == 22.26


def test_no_career_file():
    with pytest.raises(ValueError):
        _check_career_file("var careerjs = 0;", "Someone")


def test_plot():
    data = _build_table(_parse_js_array(male), pd.Timestamp("1986-06-03"))
    data["player"] = "Rafael Nadal"
    fig = plot_age_gap(data)
    assert len(fig.axes[0].collections) == 2
    assert fig.axes[0].get_title() == "Rafael Nadal's Professional Matches, Age 15 to 15"
