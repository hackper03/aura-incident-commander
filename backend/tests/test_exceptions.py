# from fastapi.testclient import TestClient

# from backend.app.main import app

# client = TestClient(app, raise_server_exceptions=False)


# def test_unhandled_exception_returns_500():
#     response = client.get("/test-error")

#     assert response.status_code == 500
#     assert response.json()["error"]["code"] == "INTERNAL_SERVER_ERROR"


# def test_error_response_contains_request_id():
#     response = client.get(
#         "/test-error",
#         headers={"X-Request-ID": "aura-test-001"},
#     )

#     assert response.status_code == 500
#     assert response.headers["x-request-id"] == "aura-test-001"
#     assert response.json()["error"]["request_id"] == "aura-test-001"
