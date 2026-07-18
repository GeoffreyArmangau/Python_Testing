import pytest
import server
from utils import load_clubs, load_competitions


@pytest.fixture
def client():
    server.clubs = load_clubs()
    server.competitions = load_competitions()
    return server.app.test_client()


class TestPastCompetition:

    def test_cannot_book_past_competition(self, client):
        response = client.post('/purchasePlaces', data={
            'competition': 'Spring Festival',
            'club': 'Simply Lift',
            'places': '1'
        })
        assert b'You cannot book a past competition' in response.data
