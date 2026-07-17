import json


def load_clubs():
    with open('clubs.json') as c:
        return json.load(c)['clubs']


def load_competitions():
    with open('competitions.json') as comps:
        return json.load(comps)['competitions']
