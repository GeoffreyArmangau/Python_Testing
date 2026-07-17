import pytest
import server
from utils import load_clubs, load_competitions


@pytest.fixture
def clubs():
    return load_clubs()


@pytest.fixture
def competitions():
    return load_competitions()


class TestShowSummary:

    def test_login_unknown_email(self, clubs):
        server.clubs = clubs
        with server.app.test_client() as client:
            response = client.post('/showSummary', data={'email': 'unknown@example.com'})
            assert response.status_code == 200

    def test_login_unknown_email_returns_error(self, clubs):
        server.clubs = clubs
        with server.app.test_client() as client:
            response = client.post('/showSummary', data={'email': 'unknown@example.com'})
            assert b"Sorry, that email was not found." in response.data

    def test_login_known_email_returns_welcome(self, clubs, competitions):
        server.clubs = clubs
        server.competitions = competitions
        with server.app.test_client() as client:
            response = client.post('/showSummary', data={'email': 'john@simplylift.co'})
            assert response.status_code == 200
            assert b'Welcome' in response.data
