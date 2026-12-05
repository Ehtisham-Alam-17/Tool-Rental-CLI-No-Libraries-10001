comments = {}
offshelf = {}
stock = {}
cart = {}
tools_name_a = []
tools_name_r = []
password = 12345678
while True:
    print("---------------------------------------")
    print("Welcome sir please identify yourself...")
    print("---------------------------------------")
    print("1. Customer..")
    print("2. Staff member..")
    print("3. Exit..")
    print("---------------------------------------")
    x = input()
    try:
        op = int(x)
    except:
        print("Invalid number! Please type a valid number...")
        continue
    if op == 1:
        while True:
            print("Welcome sir how would you like us to assit you??")
            print("1. Rent new tools..")
            print("2. Return old tools..")
            print("3. Return to the main menu..")

    elif op == 2:
        while True:
            print("Enter the password: ")
    elif op == 3:
        print("Thanks for visiting sir...")
        break
    else:
        print("Invalid number! Please type a valid number...")
        continue