from functions_framework import create_app


def test_hello_webhook_returns_message_and_time():
    client = create_app("hello_webhook", "main.py").test_client()

    response = client.get("/")

    assert response.status_code == 200
    data = response.get_json()
    assert data["message"] == "Hello, World!"
    assert "time" in data
