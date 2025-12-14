def calculate_total(expences) :

    category_total = {}
    total = 0
    max_product = ""
    min_product = ""
    max_price = float("-inf")
    min_price = float("inf")

    if expences :
       for expence in expences:
            total += expence["price"]
            if expence["price"] > max_price:
                max_price = expence["price"]
                max_product = expence["product"]
            if expence["price"] < min_price:
                min_price = expence["price"]
                min_product = expence["product"]

            if expence["category"] in category_total :
                category_total[expence["category"]] += expence["price"]
            else :
                category_total[expence["category"]] = expence["price"]
       return {"total price": total,"most expensive " : max_product,"price of exp product" : max_price,"most cheap" : min_product,"price of che product" : min_price, "total per category": category_total}

    else :

       return {}