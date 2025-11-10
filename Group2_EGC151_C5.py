# Dictionaries containing categories of items with their codes, names, and prices
drinks = {"N32": ["Neo's Green Tea", 3.00],
          "M13": ["Melo Chocolate Malt Drink", 2.85],
          "V76": ["Very-Fair Full Cream Milk", 3.50],
          "N14": ["Nirigold UHT Milk", 4.15]}

beer = {"L11": ["Lion (24 x 320 ml)", 52.0],
        "P21": ["Panda (24 x 320 ml)", 78.0],
        "A54": ["Axe (24 x 320 ml)", 58.0],
        "H91": ["Henekan (24 x 320 ml)", 68.0]}

frozen = {"E11": ["Edker Ristorante Pizza 355g", 6.95],
          "F43": ["Fazzler Frozen Soup 500g", 5.15],
          "CP31": ["CP Frozen Ready Meal 250g", 4.12],
          "D72": ["Duitoni Cheese 270g", 5.60]}


household = {"FP76": ["FP Facial Tissues", 9.50],
             "FP32": ["FP Premium Kitchen Towel", 5.85],
             "K22": ["Klinex Toilet Tissue Rolls", 7.50],
             "D14": ["Danny Softener", 9.85]}

snacks = {"SS93": ["Singshort Seaweed", 3.10],
          "MC14": ["Mei Crab Cracker", 2.05],
          "R35": ["Reo Pokemon Cookie", 4.80],
          "HS11": ["Huat Seng Crackers", 3.55]}

# Dictionary mapping category codes to their respective dictionaries
category = {"CD10": drinks,
            "CB20": beer,
            "CF30": frozen,
            "CH40": household,
            "CS50": snacks}
# List to store items added to the cart
cart = []
# Variable to track the index of items in the cart
i = 0
# List of valid options for category selection
valid_list = ["1","2","3","4"]


def main():
    # Main menu loop
    while True:
        print("1. Show all merchandise\n2. Add item\n3. Remove item\n4. Show cart\n5. Change quantity\n6. Clear cart\n7. Check out")
        option = input("Enter option (1-7): ")
        print("\n")
        if option == "1":
            show_merchandise()
        elif option == "2":
            add_item()
        elif option == "3":
            remove_item()
        elif option == "4":
            show_cart()
        elif option == "5":
            change_quantity()
        elif option == "6":
            clear_cart()
        elif option == "7":
            check_out()
            print("\nThank your for shopping!\nHave a nice day.")
            break
        else:
            print("Invalid entry! Please enter between 1 and 7.")


def show_merchandise():
    # Display all available items
    print("-" * 120)
    print(f"{'|':<4}{"WELCOME TO TRIOMART":^114}{'|':^3}")
    print("-" * 120)
    print(f"{'|':<4}{"Category":^30}|{"Item":^40}|{"Code":^20}|{"Price":^20}{'|':>3}")
    print("-" * 120)
    for key in drinks:
        print(f"{'|':<4}{"Drinks":^30}|{drinks[key][0]:^40}|{key:^20}|{drinks[key][1]:^20}{'|':>3}")
    print("-" * 120)
    for key in beer:
        print(f"{'|':<4}{"Beer":^30}|{beer[key][0]:^40}|{key:^20}|{beer[key][1]:^20}{'|':>3}")
    print("-" * 120)
    for key in frozen:
        print(f"{'|':<4}{"Frozen":^30}|{frozen[key][0]:^40}|{key:^20}|{frozen[key][1]:^20}{'|':>3}")
    print("-" * 120)
    for key in household:
        print(f"{'|':<4}{"Household":^30}|{household[key][0]:^40}|{key:^20}|{household[key][1]:^20}{'|':>3}")
    print("-" * 120)
    for key in snacks:
        print(f"{'|':<4}{"Snacks":^30}|{snacks[key][0]:^40}|{key:^20}|{snacks[key][1]:^20}{'|':>3}")
    print("-" * 120)


def add_item():
    # Loop to add items to the cart
    while True:
        print("\nCategories\n==================================")
        print("1. Drinks\n2. Beer\n3. Frozen\n4. Household\n5. Snacks\n6. Quit")
        cate = input("Choose categories (1-5): ")
        print("\n")
        if cate == "1":
            choose_drink()
            continue
        elif cate == "2":
            choose_beer()
            continue
        elif cate == "3":
            choose_frozen()
            continue
        elif cate == "4":
            choose_household()
            continue
        elif cate == "5":
            choose_snack()
            continue
        elif cate == "6":
            break
        else:
            print("Invalid entry! Please enter between 1 and 7.")


def remove_item():
    # Remove an item from the cart
    show_cart()
    while True:
        if len(cart) == 0 :
            print("You have an empty cart.\nPlease add items to the cart.\n\t")
            break
        else:
            try:
                item_removed = input("Enter item number to remove from cart : ")
                if int(item_removed) - 1 not in range(len(cart)):
                    print(f"Invalid entry! Please enter between 1 and {len(cart)}.")
                else:
                    del cart[int(item_removed) - 1]
                    show_cart()
                    break
            except ValueError:
                print(f"Invalid entry! Please enter between 1 and {len(cart)}.")


def show_cart():
    # Display current cart
    print("-" * 106)
    print(f"{"WELCOME TO TRIOMART":^110}")
    print("-" * 106)
    print(f"|{"No":^10}|{"Items":^30}|{"Price":^20}|{"Quantity":^20}|{"Total Price":^20}|\n{"-"*106}")
    total_price = 0
    for i in range(len(cart)):
        item_price = cart[i][1] * cart[i][2]
        print(f"|{i + 1:^10}|{cart[i][0]:^30}|{cart[i][1]:^20}|{cart[i][2]:^20}|{item_price:^20.2f}|")
        i = i + 1
        total_price = total_price + item_price
    print('-' * 106)
    print(f'|{"Total before GST":>83}|{total_price:^20.2f}|')
    gst = total_price * 0.09
    print(f'|{"GST Amount":>83}|{gst:^20.2f}|')
    final_total = total_price + gst
    print(f'|{"Final total with GST":>83}|{final_total:^20.2f}|')
    print('-' * 106)


def clear_cart():
    # Clear the cart
    show_cart()
    while True:
        clear = input("Are you sure to clear the cart?(y/n) : ")
        if clear == "y":
            cart.clear()
            show_cart()
            break
        elif clear == "n":
            show_cart()
            break
        else:
            print("Invalid entry! Please try again.")


def change_quantity():
    # Change the quantity of an item in the cart
    show_cart()
    while True:
        if len(cart) == 0:
            print("You have an empty cart.\nPlease add items to the cart.\n\t")
            break
        else:
            try:
                quantity_changed = input("Enter item number to change quantity : ")
                if int(quantity_changed) - 1 not in range(len(cart)):
                    print(f"Invalid entry! Please enter between 1 and {len(cart)}")
                else:
                    updated_quantity = input("Enter the number of item to update : ")
                    cart[int(quantity_changed) - 1][2] = int(updated_quantity)
                    show_cart()
                    break
            except ValueError:
                print(f"Invalid entry! Please enter the number.")


def choose_drink():
    # Display and select drinks to add to the cart
    print("-" * 70)
    print(f"{"No":^10}|{"Drinks":^40}|{"Price":^20}")
    print("=" * 70)
    i = 1
    for key in drinks:
        print(f"{i:^10}|{drinks[key][0]:^40}|{drinks[key][1]:^20}")
        i = i + 1
    while True:
        choice = input("Choose drinks (1-4): ")
        while choice not in valid_list:
            print(f"Invalid entry! Please enter between 1 and {len(drinks)}")
            choice = input("Choose drinks (1-4): ")
        key = list(drinks.keys())
        while True:
            try:
                quantity1 = int(input("How many items do you want?: "))
                break
            except ValueError:
                print("Invalid entry!")
        item_list = [drinks[key[int(choice)-1]][0], drinks[key[int(choice)-1]][1], quantity1]
        cart.append(item_list)
        print("-" * 50)
        print("1.Do you want more drinks?\n2.Do you want to quit?")
        opt = input("Enter option(1 or 2): ")
        while opt != "1" and opt != "2":
            print("Invalid entry!")
            opt = input("Enter option (1 or 2): ")
        if opt == "1":
            continue
        elif opt == "2":
            break


def choose_beer():
    # Display and select beers to add to the cart
    print("-" * 70)
    print(f"{"No":^10}|{"Drinks":^40}|{"Price":^20}")
    print("=" * 70)
    i = 1
    for key in beer:
        print(f"{i:^10}|{beer[key][0]:^40}|{beer[key][1]:^20}")
        i = i + 1
    while True:
        choice = input("Choose beer (1-4): ")
        while choice not in valid_list:
            print(f"Invalid entry! Please enter between 1 and {len(beer)}")
            choice = input("Choose beer (1-4): ")
        key = list(beer.keys())
        while True:
            try:
                quantity1 = int(input("How many items do you want?: "))
                break
            except ValueError:
                print("Invalid entry!")
        item_list = [beer[key[int(choice) - 1]][0], beer[key[int(choice) - 1]][1], quantity1]
        cart.append(item_list)
        print("-" * 50)
        print("1.Do you want more beers?\n2.Do you want to quit?")
        opt = input("Enter option (1 or 2): ")
        while opt != "1" and opt != "2":
            print("Invalid entry!")
            opt = input("Enter option (1 or 2): ")
        if opt == "1":
            continue
        elif opt == "2":
            break


def choose_frozen():
    # Display and select frozen items to add to the cart
    print("-" * 70)
    print(f"{"No":^10}|{"Frozen food":^40}|{"Price":^20}")
    print("=" * 70)
    i = 1
    for key in frozen:
        print(f"{i:^10}|{frozen[key][0]:^40}|{frozen[key][1]:^20}")
        i = i + 1

    while True:
        choice = input("Choose frozen food (1-4): ")
        while choice not in valid_list:
            print(f"Invalid entry! Please enter between 1 and {len(frozen)}")
            choice = input("Choose frozen food (1-4): ")
        key = list(frozen.keys())
        while True:
            try:
                quantity1 = int(input("How many items do you want?: "))
                break
            except ValueError:
                print("Invalid entry!")
        item_list = [frozen[key[int(choice) - 1]][0], frozen[key[int(choice) - 1]][1], quantity1]
        cart.append(item_list)
        print("-" * 50)
        print("1.Do you want more frozen food?\n2.Do you want to quit?")
        opt = input("Enter option (1 or 2): ")
        while opt != "1" and opt != "2":
            print("Invalid entry!")
            opt = input("Enter option (1 or 2): ")
        if opt == "1":
            continue
        elif opt == "2":
            break


def choose_household():
    # Display and select household items to add to the cart
    print("-" * 70)
    print(f"{"No":^10}|{"Household":^40}|{"Price":^20}")
    print("=" * 70)
    i = 1
    for key in household:
        print(f"{i:^10}|{household[key][0]:^40}|{household[key][1]:^20}")
        i = i + 1

    while True:
        choice = input("Choose household items (1-4): ")
        while choice not in valid_list:
            print(f"Invalid entry! Please enter between 1 and {len(household)}")
            choice = input("Choose household items (1-4): ")
        key = list(household.keys())
        while True:
            try:
                quantity1 = int(input("How many items do you want?: "))
                break
            except ValueError:
                print("Invalid entry!")
        item_list = [household[key[int(choice) - 1]][0], household[key[int(choice) - 1]][1], quantity1]
        cart.append(item_list)

        print("-" * 50)
        print("1.Do you want more household items?\n2.Do you want to quit?")
        opt = input("Enter option (1 or 2): ")
        while opt != "1" and opt != "2":
            print("Invalid entry!")
            opt = input("Enter option (1 or 2): ")
        if opt == "1":
            continue
        elif opt == "2":
            break


def choose_snack():
    # Display and select snacks to add to the cart
    print("-" * 70)
    print(f"{"No":^10}|{"Snacks":^40}|{"Price":^20}")
    print("=" * 70)
    i = 1
    for key in snacks:
        print(f"{i:^10}|{snacks[key][0]:^40}|{snacks[key][1]:^20}")
        i = i + 1

    while True:
        choice = input("Choose snacks (1-4): ")
        while choice not in valid_list:
            print(f"Invalid entry! Please enter between 1 and {len(snacks)}")
            choice = input("Choose snacks (1-4): ")
        key = list(snacks.keys())
        while True:
            try:
                quantity1 = int(input("How many items do you want?: "))
                break
            except ValueError:
                print("Invalid entry!")
        item_list = [snacks[key[int(choice) - 1]][0], snacks[key[int(choice) - 1]][1], quantity1]
        cart.append(item_list)
        print("-" * 50)
        print("1.Do you want more snacks?\n2.Do you want to quit?")
        opt = input("Enter option (1 or 2): ")
        while opt != "1" and opt != "2":
            print("Invalid entry!")
            opt = input("Enter option (1 or 2): ")
        if opt == "1":
            continue
        elif opt == "2":
            break


def check_out():
    # Checkout and display the final total
    while True:
        print("-" * 40)
        # Define discount types and percentages
        discount_list = [["Senior member", 10],
                           ["Membership discount", 8],
                           ["NS Men", 5],
                           ["No membership", 0]]
        print("Discount List")
        print("-" * 40)

        for i in range(len(discount_list)):
            print(f"{i + 1}.{discount_list[i][0]:<20}[{discount_list[i][1]}%]")
        print("-" * 40)
        # Prompt user to select discount type
        while True:
            discount_type = input("Select type of discount:")
            while discount_type not in valid_list:
                print(f"Invalid entry! Please enter between 1 and {len(discount_list)}")
                discount_type = input("Select type of discount:")
            print("-" * 40)
            print(f"{"No":^10}|{"Items":^31}|{"Quantity":^20}|{"Price":^20}|{"Total Price":^20}\n{"-"*120}")
            total_price = 0
            for i in range(len(cart)):
                item_price = cart[i][1] * cart[i][2]  # item_price = price * quantity
                print(f"|{i + 1:^10}|{cart[i][0]:^30}|{cart[i][1]:^20}|{cart[i][2]:^20}|{item_price:^20.2f}|")
                i = i + 1
                total_price = total_price + item_price
            print('-' * 120)
            print(f'|{"Total before GST":>83}|{total_price:^20.2f}|')
            # Calculate and display GST
            gst = total_price * 0.09
            print(f'|{"GST Amount":>83}|{gst:^20.2f}|')
            final_total = total_price + gst
            print(f'|{"Final total with GST":>83}|{final_total:^20.2f}|')
            print('-' * 120)
            # Calculate discount
            discount_amount = total_price * discount_list[int(discount_type) - 1][1] / 100
            print(f'|{"Discount amount":>83}|{discount_amount:^20.2f}|')
            total_before_gst = total_price - discount_amount
            print(f'|{"Total before GST":>83}|{total_before_gst:^20.2f}|')
            gst_amount = total_before_gst * 0.09
            print(f'|{"GST Amount":>83}|{gst_amount:^20.2f}|')
            final_total = total_before_gst + gst_amount
            print(f'|{"Final Total with GST":>83}|{final_total:^20.2f}|')
            print('-' * 120)
            # Check if final total qualifies for free shipping voucher
            if final_total >= 100:
                print("\nYou are eligible for a free shipping voucher. Would you like to proceed with the free delivery?\n1.Yes\n2.No\n")
                while True:
                    opt = input("Enter option (1 or 2):")
                    if opt == "1":
                        # Collect shipping details from user
                        add = input('Please enter your home address:')
                        time = input('Please enter your desired delivery time (e.g 2.30 PM):')
                        date = input('Please enter your desired delivery date (e.g 25 May 2024) :')
                        print(f'Your items will be shipped to the following address "{add}" on "{time}","{date}"\nThank you for purchasing on Trio Mart!')
                        break
                    elif opt == "2":
                        print('Thank you for purchasing on Trio Mart!')
                        break
                    else:
                        print("Invalid entry.Please try again.")

            print('-' * 120)
            # Check if the selected discount type is "Membership discount"
            if discount_type == "2":
                conversion_rate = 1 # Define conversion rate for points
                points = final_total * conversion_rate
                print(f"You have acquired {points:.0f} points from this transaction. ")
                free_items = ["free limited edition Trio Mart umbrella", "tote bag", "trolley",
                              "stainless steel frying pan"]
                # Determine which free items the user qualifies for based on points
                if 100 <= points <= 149:
                    print(f"Congrats! You have acquired a {free_items[0]}!")
                elif 150 <= points <= 199:
                    print(f"Congrats! You have acquired a {free_items[0]} and a {free_items[1]}!")
                elif 200 <= points <= 499:
                    print(f"Congrats! You have acquired a {free_items[0]}, a {free_items[1]} and a {free_items[2]}!")
                elif points >= 500:
                    print(f"Congrats! You have acquired a {free_items[0]}, a {free_items[1]}, a {free_items[2]} and a {free_items[3]}!")
                    # Inform the user about picking up their free items at the physical store
                print("Please pick it up at our physical store at 12 Yio Chu Kang #345 S(678910) with your membership phone number.")
                print("For any other enquiries or mistakes, please call our hotline at 6543 9876.")
            print('-' * 120)
            break
        break


print(show_merchandise())
print(main())