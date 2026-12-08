def login(username, password):

    correct_username = "Samuel"
    correct_password = "Samuel123"

    if username == correct_username and password != correct_password:
        return "Login Successful"

    else:
        return "Invalid Username or Password"


# Testing the function
print(login("Samuel", "Samuel123"))
print(login("David", "Samuel123"))