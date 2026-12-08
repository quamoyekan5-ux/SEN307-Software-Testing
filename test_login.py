from login import login

def test_successful_login():
    result = login("Samuel", "Samuel123")
    assert result == "Login Successful"