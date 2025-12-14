def input_data():
    expences = []
    category_list = ["food","transport","tools","education","healthcare","shopping","entertainment","bills","other"]

    while True:
        product = input("Enter the product name ,'done' to stop or 'quit' to quit the program: ").lower().strip()

        if product == 'done':
            break
        if product == 'quit':
            print("Quitting...")
            break
        if product == "" :
            print("Please enter a product name.")
            continue
        category = input(f"choose one of following options {category_list} ").lower().strip()

        if category == "done" :
            break
        if category not in category_list:
            continue

        try :
            price = float(input("Enter the product price: "))
            if price < 0 :
                print("Please enter a product price.")
                continue
        except ValueError:
            print("Please enter a product price.")
            continue
        expences.append({"product": product, "category": category, "price": price})

    return expences