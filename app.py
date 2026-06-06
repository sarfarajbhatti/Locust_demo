from locust import HttpUser,task,between

class MyStressTestUser(HttpUser):
    wait_time= between(1,2)

    @task
    def health_check(self):
        self.client.get("/health")
        
    @task(2)
    def home(self):
        self.client.get("/")