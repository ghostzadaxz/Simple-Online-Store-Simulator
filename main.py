inv = ["Product A"] * 4 + ["Product C"] * 3 + ["Product D"] + ["Product F"] * 2 + ["Product G"] + ["Product H"] * 3 + ["Product I"] + ["Product J"] * 2
catalog = {
    "Product A": 15,
    "Product B": 5,
    "Product C": 30,
    "Product D": 20,
    "Product E": 45,
    "Product F": 100,
    "Product G": 10,
    "Product H": 75,
    "Product I": 60,
    "Product J": 50  
    }

cart = []

print("Welcome to our store! Check the catalog for anything you're looking for!")
for item in catalog:
    print("\n" + str(item) + ": $" + str(catalog[item]))
    
order = input("Please, type the items you wish to buy: ")
order = order.lower().split()
for i, word in enumerate(order):
    if "," in word:
        order[i] = order[i][:-1]
