import json
import os

if os.path.exists("products.json"):
    with open("products.json", "r") as f:
        products = json.load(f)
else:
    products = []


def add_product(products):
    product_id = int(input("enter product id: "))
    for p in products:
        if p["product_id"]== product_id:
            print("duplicate product_id")
            return products
    product_name = input("enter product name: ")
    for p in products:
        if p["product_name"]== product_name:
            print("duplicate product_name")
            return products
    
    price = float(input("enter product price: "))
    quantity = int(input("enter total quantity: "))
    products.append({"product_id": product_id,
                     "product_name": product_name,
                     "price": price,
                     "quantity": quantity})
    return products

    
def remove_products(products):
    product_id = int(input("Enter product_id: "))
    found = False
    for p in products:
        if p["product_id"] == product_id:
            products.remove(p)
            found = True
            print("remove sucessfully")
           
            break
    if not found:
        print("product_id is invalid")
    return products
def update_products(products):
     product_id = int(input("Enter product_id: "))
     found = False
     for p in products:
         if p["product_id"] == product_id:
             found = True
             print(f"currant quantity {p['quantity']}")
             press = input(f"press i for increase quantity or press d for decrease quantity").lower()
             if press == "i":
                 qty = int(input("enter quantity to add"))
                 p["quantity"] += qty
                 print("Quantity increased successfully!")
             elif press == "d":
                 qty = int(input("enter quantity to remove"))
                 if qty <= p["quantity"]:
                    p["quantity"] -= qty
                    print("Quantity remove successfully!")
                 else:
                     print("not enough quantity to remove")
             else:
                 print("plz select i or d")

             return products
     if not found:
            print("invalid product_id")
     return products
                 
         
def generate_bill(products):
    bill_item = []
    subtotal = 0
    while True:
     product_id = int(input("Enter product_id to buy: "))
     qty = int(input("how much quantity to u want to buy: "))
    
     found = False
     for p in products:
        if p["product_id"] == product_id:
            found = True
            
            if qty <= p["quantity"]:
                bill = qty * p["price"]
                p["quantity"] -= qty
                bill_item.append({"product_name":p["product_name"],
                                  "quantity": qty,
                                  "price":p["price"],
                                  "Total": bill})
                subtotal += bill
                print(f"added {qty} * {p['product_name']} to bill")
            else:
                print("stock is not enough")
            break
     if not found:
        print("invalid id")
     more = input("Add more items? (yes/no): ").lower()
     if more != "yes":
        break
    discount = 0
    if subtotal > 100:
        discount = subtotal * 0.05
        
    final_total = subtotal - discount
    print(f"\n=====total bill=========")
    for item in bill_item:
       
        print("product name:",item["product_name"],
              "QTY:", item["quantity"],
              "price:",item["price"],
              "Total:",item["Total"])
    print(f"\nSubtotal: {subtotal}")
    print(f"Discount: {discount}")
    print(f"Final Total: {final_total}")
    print("==========================")
    return products
        

    
    
while True:
    print("\n====== STORE MENU ======")
    print("1. add_product")
    print("2. remove product")
    print("3. update product")
    print("4. generate bill")
    print("5. Exit")
    choice =  input("enter your choice: ")
    if choice == "1":
        add_product(products)
    elif choice == "2":
        remove_products(products)
    elif choice == "3":
        update_products(products)
    elif choice == "4":
        generate_bill(products)
    elif choice == "5":
        exit
    else:
        print("invalid selction plz choise right number")