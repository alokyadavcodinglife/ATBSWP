from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    wait_time = between(0.1, 0.5)  # Simulates a real user pause between requests

    @task
    def reload_page(self):
        self.client.get("/")  # This hits http://192.168.100.113:3000/
