import pytest
import server
from utils import load_clubs


@pytest.fixture
def client():
    server.clubs = load_clubs()
    return server.app.test_client()


class TestPointsBoard:

    def test_public_points_board(self, client):
        response = client.get('/points')
        assert response.status_code == 200
        assert b'Simply Lift' in response.data
        assert b'Iron Temple' in response.data
        assert b'She Lifts' in response.data
