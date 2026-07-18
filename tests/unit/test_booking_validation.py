import pytest
import server
from utils import load_clubs, load_competitions


@pytest.fixture
def client():
    server.clubs = load_clubs()
    server.competitions = [
        {'name': 'Fall Classic', 'date': '2030-01-01 10:00:00', 'numberOfPlaces': '22'}
    ]
    return server.app.test_client()


class TestBookingValidation:

    def test_cannot_book_more_than_12_places(self, client):
        response = client.post('/purchasePlaces', data={
            'competition': 'Fall Classic',
            'club': 'Simply Lift',
            'places': '13'
        })
        assert b'You cannot book more than 12 places' in response.data

    def test_cannot_book_with_insufficient_points(self, client):
        response = client.post('/purchasePlaces', data={
            'competition': 'Fall Classic',
            'club': 'Iron Temple',
            'places': '5'
        })
        assert b'You do not have enough points' in response.data

    def test_cannot_book_more_places_than_available(self, client):
        server.competitions = [{'name': 'Fall Classic', 'date': '2030-01-01 10:00:00', 'numberOfPlaces': '5'}]
        response = client.post('/purchasePlaces', data={
            'competition': 'Fall Classic',
            'club': 'Simply Lift',
            'places': '6'
        })
        assert b'Not enough places available' in response.data
