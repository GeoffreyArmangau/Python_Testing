import pytest
import server
from utils import load_clubs, load_competitions


@pytest.fixture
def client():
    server.clubs = load_clubs()
    server.competitions = load_competitions()
    return server.app.test_client()


class TestBooking:

    def test_book_valid_club_and_competition(self, client):
        response = client.get('/book/Fall Classic/Simply Lift')
        assert b'Places available' in response.data

    def test_book_unknown_club_or_competition(self, client):
        response = client.get('/book/Unknown Competition/Unknown Club')
        assert b'Something went wrong' in response.data
