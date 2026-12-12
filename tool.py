comments = []
offshelf = {}
initial_stock = {"Hammer" : {"price":80, "quantity":20}, "Pliers":{"price":50, "quantity":20}, "Chainsaw":{"price":150, "quantity":20}}
stock = initial_stock
tools_name_a = ["Hammer", "Pliers", "Chainsaw"]
tools_name_r = []
limit = 15
password = 12345678
def rent_tools():
     cart = {}
     while True:
        c = 1
        for x in stock:
            print(f"{c}. {x} ${stock[x]["price"]}, Available quantity: {stock[x]["quantity"]}")
            c+=1
        print(f"{c}. View cart...")
        print(f"{c+1}. Checkout...")
        print(f"{c+2}. Exit...")
        x2 = input()
        try:
            op2 = int(x2)
        except:
            print("Invalid number! Please type a valid number...")
            continue
        if op2 <= len(tools_name_a) and op2 > 0:
            quan = 0
            if len(cart)>0:
                for x in cart:
                    quan += cart[x]["quantity"]
            if quan < 15:

                if tools_name_a[op2-1] not in cart:
                    cart[tools_name_a[op2-1]] = {"price": stock[tools_name_a[op2-1]]["price"], "quantity":1}
                    print(f"{tools_name_a[op2-1]} added to the cart succesfuly..")
                    stock[tools_name_a[op2-1]]["quantity"] -= 1
                    continue
                elif tools_name_a[op2-1] in cart:
                    cart[tools_name_a[op2-1]]["quantity"] += 1
                    print(f"{tools_name_a[op2-1]} added to the cart succesfuly..")
                    stock[tools_name_a[op2-1]]["quantity"] -= 1
                    continue
                else:
                    print("Error! Please try again...")
                    continue
            else:
                print("Maximum tool limit reaches. Please checkout, Thankyou!")
                continue
        elif op2 == len(tools_name_a) + 1:
            p = 1
            total = 0
            for x in cart:
                print(f"{p}. {x} {cart[x]["quantity"]}x ${cart[x]["quantity"] * cart[x]["price"]}")
                p += 1
                total += cart[x]["quantity"] * cart[x]["price"]
            print(f"Total: ${total}")
        elif op2 == len(tools_name_a) + 2:
            p = 1
            total = 0
            for x in cart:
                print(f"{p}. {x} {cart[x]["quantity"]}x ${cart[x]["quantity"] * cart[x]["price"]}")
                p += 1
                total += cart[x]["quantity"] * cart[x]["price"]
            print(f"Total: ${total}")
            discount = 0
            d_total = 0
            if total < 400:
                discount = 0
                d_total = total
            elif total < 600:
                discount = (total//100)*5
                d_total = total - discount
            elif total < 800:
                discount = (total//100)*10
                d_total = total - discount
            elif total < 1000:
                discount = (total//100)*15
                d_total = total - discount
            elif total > 999:
                discount = (total//100)*20
                d_total = total - discount
            print(f"Discount applied: ${discount}")
            print(f"Payable amount: ${d_total}")
            print("Thanks for shopping with us. Please leave us some feedback:")
            com = input()
            comments.append(com)
            offshelf = cart
            cart = {}
            break
        elif op2 == len(tools_name_a) + 3:
            break
        else:
            print("Error! Please try again...")
            continue









def return_tools():
    print("return")
def rules():
    print("rules")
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
            print("------------------------------------------------")
            print("Welcome sir how would you like us to assit you??")
            print("1. Rent new tools..")
            print("2. Return old tools..")
            print("3. Rules and regulations..")
            print("4. Return to the main menu..")
            x1 = input()
            try:
                op1 = int(x1)
            except:
                print("Invalid number! Please type a valid number...")
                continue
            if op1 == 1:
                rent_tools()
            elif op1 == 2:
                return_tools()
            elif op1 == 3:
                rules()
            elif op1 == 4:
                break
            else:
                print("Invalid number! Please type a valid number...")
    elif op == 2:
        while True:
            print("Enter the password: ")
    elif op == 3:
        print("Thanks for visiting sir...")
        break
    else:
        print("Invalid number! Please type a valid number...")
        continue