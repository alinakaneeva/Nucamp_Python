def show_homepage():
    print("")
    print("        === DonateMe Homepage ===         ")
    print("------------------------------------------")
    print("| 1.    Login     | 2.    Register       |")
    print("------------------------------------------")
    print("------------------------------------------")
    print("| 3.    Donate    | 4.    Show Donations |")
    print("------------------------------------------")
    print("|           5.    Exit                   |")
    print("------------------------------------------")

def donate(username):
    donation_amt = float(input("\nEnter amount to donate: "))
    donation_string = f"{username} donated ${donation_amt}"
  
    print(f"Thank you {username} for your donation!")
    return donation_string

def show_donations(donations):
    print("\n--- All Donations ---")

    if len(donations) == 0:
        print("Currently, there are no donations.")
        return
    
    #total = 0
    for donation in donations:
        print(f"{donation}")
        #total += donation

    #print(f"Total = ${total:.2f}")

