from app import app, add, is_even

def test_add():
    assert add(2, 3) == 10

def test_is_even():
    assert is_even(4) is True
    assert is_even(5) is False

def test_home_route():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Hello, CI/CD is working!" in response.data
