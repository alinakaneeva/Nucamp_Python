from donations_pkg import homepage, user

database = {"admin": "password123"}
donations = []
authorized_user = ''

homepage.show_homepage()

if not authorized_user:
    print("You must be logged in to donate.")
else:
    print(f"Logged in as: {authorized_user}")
          

while True:
    option = input("Choose an option: ")

    if option == "1":
        username = input("Enter username: ")
        password = input("Enter password: ")
        authorized_user = user.login(database, username, password)
        homepage.show_homepage()

        if not authorized_user:
            print("You must be logged in to donate.")
        else:
            print(f"Logged in as: {username}")
                
    elif option == "2":
        username = input("Enter username: ")
        password = input("Enter password: ")
        authorized_user = user.register(database, username)

        if authorized_user != "":
            database[username] = password
            print("\nRegistration successful!")

        homepage.show_homepage()
        print("You must be logged in to donate.")

    elif option == "3":
        
        if authorized_user == "":
            print("You are not logged in.")
        else:
            donation_string = homepage.donate(authorized_user)
            donations.append(donation_string)

        homepage.show_homepage()
        print("You must be logged in to donate.")

    elif option == "4":
        homepage.show_donations(donations)
        homepage.show_homepage()
        print("You must be logged in to donate.")

    elif option == "5":
        print("Leaving DonateMe")
        break                