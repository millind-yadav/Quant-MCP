from locust import HttpUser, task, between

class QuantMcpUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def health_check(self):
        self.client.get("/health")

    @task
    def mock_mcp_query(self):
        # We need a valid X-API-Key or we get 403. Assuming 'dev_default' for local test.
        headers = {"X-API-Key": "dev_default"}
        payload = {"jsonrpc": "2.0", "id": 1, "method": "CALL", "tool": "get_prices"}
        self.client.post("/mcp/run_tool", json=payload, headers=headers)
