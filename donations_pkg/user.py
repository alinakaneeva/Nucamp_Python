def login(database, username, password):
    username = username.lower()
    
    if username in database:
        if database[username] == password:
            print(f"Welcome, {username}!")
            return username
        else:
            print("Login failed: Incorrect password")
            return ""
    else:
        print("User not found. Please register.")
        return ""
    
def register(database, username):
    username = username.lower() 

    if username in database:
        print("Username already registered.")
        return ""
    else:
        print(f"{username} has been registered.")
        return username
    