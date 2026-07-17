import pytest
import server
from utils import load_clubs, load_competitions


@pytest.fixture
def clubs():
    return load_clubs()


@pytest.fixture
def competitions():
    return load_competitions()


class TestPurchasePlaces:

    def test_purchase_deducts_club_points(self, clubs, competitions):
        server.clubs = clubs
        server.competitions = competitions
        with server.app.test_client() as client:
            response = client.post('/purchasePlaces', data={
                'club': 'Simply Lift',
                'competition': 'Spring Festival',
                'places': '3'
            })
        assert b'Points available: 10' in response.data
