import server
from utils import load_clubs, load_competitions


class TestServerIntegration:

    def test_full_booking_flow(self):
        clubs = load_clubs()
        competitions = load_competitions()

        server.clubs = clubs
        server.competitions = [
            {'name': 'Spring Festival', 'date': '2030-01-01 10:00:00', 'numberOfPlaces': '25'}
        ]

        with server.app.test_client() as client:
            response = client.get('/')
            assert response.status_code == 200

            response = client.post('/showSummary', data={'email': 'john@simplylift.co'})
            assert b'Welcome' in response.data

            response = client.get('/book/Spring Festival/Simply Lift')
            assert b'Places available' in response.data

            response = client.post('/purchasePlaces', data={
                'competition': 'Spring Festival',
                'club': 'Simply Lift',
                'places': '3'
            })
            assert b'Great-booking complete!' in response.data

            response = client.get('/logout')
            assert response.status_code == 302
