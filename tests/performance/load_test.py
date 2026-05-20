from locust import HttpUser, task


class LoadTest(HttpUser):

    @task
    def products(self):
        self.client.get("/products")