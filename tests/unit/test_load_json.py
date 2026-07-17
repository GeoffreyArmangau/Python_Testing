from utils import load_clubs, load_competitions


def test_load_clubs():
    data = load_clubs()
    assert type(data) is list


def test_load_competitions():
    data = load_competitions()
    assert type(data) is list
