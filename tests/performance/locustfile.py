from locust import HttpUser, task, between


class GudlftUser(HttpUser):
    wait_time = between(1, 3)

    @task(1)
    def view_points_board(self):
        self.client.get('/points')

    @task(3)
    def login(self):
        self.client.post('/showSummary', data={'email': 'john@simplylift.co'})

    @task(2)
    def view_booking_form(self):
        self.client.get('/book/Spring Festival/Simply Lift')

    @task(2)
    def purchase_places(self):
        self.client.post('/purchasePlaces', data={
            'competition': 'Spring Festival',
            'club': 'Simply Lift',
            'places': '1'
        })

    @task(1)
    def logout(self):
        self.client.get('/logout')
