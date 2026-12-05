users = {}

def register_user(login, email, password):
    if login in users or any(user["email"].lower() == email.lower() for user in users.values()):
        return False
    users[login] = {"email": email, "password": password}
    return True

def check_user(login, password):
    user = users.get(login)
    return user is not None and user["password"] == password
