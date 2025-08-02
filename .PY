def create_account():
    print("*CREATE ACCOUNT*")
    username = input("ENTER USERNAME: ")
    password = input("ENTER PASSWORD: ")
    print("*ACCOUNT SUCCESSFULLY CREATED*\n")
    return username, password


def login(username, password):
    print("*LOGIN ACCOUNT*")
    input_user = input("ENTER USERNAME: ")
    if input_user == username:
        input_pass = input("ENTER PASSWORD: ")
        if input_pass == password:
            print("*LOGIN SUCCESSFUL*\n")
            return True
        else:
            print("INCORRECT PASSWORD\n")
    else:
        print("USERNAME NOT FOUND\n")
    return False


def complaint_section():
    print("1. DAMAGED ROADS")
    print("2. PUBLIC SAFETY")
    print("3. WATER SUPPLY")
    print("4. OBSTRUCTIONS")
    print("5. CLEANLINESS")
    print("6. EXIT")

    choice = input("ENTER CHOICE: ")

    if choice in ['1', '2', '3', '4', '5']:
        issues = {
            '1': "DAMAGED ROADS",
            '2': "PUBLIC SAFETY",
            '3': "WATER SUPPLY",
            '4': "OBSTRUCTIONS",
            '5': "CLEANLINESS"
        }
        print(f"\n{issues[choice]}")
        print("GREETINGS SIR, IT'S OUR PLEASURE TO HELP YOU WITH YOUR ISSUES.")
        address = input("ADDRESS OF THE PLACE WHERE ISSUE IS HAPPENING: ")
        mobile = input("MOBILE NUMBER: ")
        description = input("DESCRIPTION ABOUT PROBLEM: ")
        print("ADD PICTURES OF THE AREA FACING ISSUES: (Image upload simulated)")

        print("\nWE WILL FILTER YOUR AREA...")
        print("CAMP WITHIN 5KM WILL SEND WORKERS TO RESOLVE THE ISSUE.")
        print("THANKS FOR SUPPORTING PUBLIC WELFARE.")
        print("PLEASE PROVIDE A REVIEW AFTER RESOLUTION.")
        print("SERVICE WITHIN 24 HOURS. CONTACT: 9306781689\n")

    elif choice == '6':
        print("THANK YOU FOR USING THE PORTAL.\n")
        return False

    else:
        print("INVALID CHOICE")
    return True


def customer_review():
    print("\n*CUSTOMER REVIEW*")
    try:
        rating = int(input("RATE OUR SERVICE (1-5): "))
        if rating < 3:
            suggestion = input("We're sorry our service didn't meet your expectations.\nPlease suggest how we can improve: ")
            print("Thanks for your valuable feedback. We'll work on improving our service.\n")
        else:
            print("Thank you for your review and support!\n")
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 5.\n")


def fake_user_detection():
    print("*FAKE USER DETECTION*")
    worker_name = input("NAME OF WORKER: ")
    worker_mobile = input("MOBILE NUMBER: ")
    area = input("ADDRESS OF AREA VISITED: ")
    fake_user_id = input("FAKE COMPLAINT USER ID: ")
    print("UPLOAD EVIDENCE IMAGE: (Image upload simulated)")
    print("WORKER APPRECIATED. HALF WAGES WILL BE PAID.\n")

    confirm_id = input("RE-ENTER FAKE USER ID TO BAN: ")
    if confirm_id == fake_user_id:
        pin = input("ENTER COMPANY PIN TO BAN USER: ")
        if pin == "668820":
            print("USER HAS BEEN SUCCESSFULLY BANNED.\n")
        else:
            print("INVALID PIN. USER NOT BANNED.\n")
    else:
        print("USER ID MISMATCH. BAN CANCELLED.\n")


# ==== Main Program Flow ====
user, pwd = create_account()

if login(user, pwd):
    while True:
        cont = complaint_section()
        if not cont:
            break
        customer_review()
        fake_user_detection()
        break  # Remove this if you want to allow multiple complaints per session
