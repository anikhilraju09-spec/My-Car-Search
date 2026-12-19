from pyexpat import model


cars= [
       {
            "brand": "Hyundai",
            "model": "Verna",
            "price in lacks": 11,
            "fuel": "petrol, Turbo petrol"
        },
       {
            "brand": "Skoda",
            "model": "Slavia",
            "price in lacks": 10,
            "fuel": "petrol, Turbo petrol"
        },
       {
            "brand": "Volkswagen",
            "model": "Virtus",
            "price in lacks": 12,
            "fuel": "petrol, Turbo petrol"
        }
    ]
print("========MyCarFinder========")
print("1. View all Available cars")
print("2. Search cars by budget")
print("3. Compare two cars")
car=int(input("SELECT YOUR OPTION:="))
if car==1:
    for c in cars:
        print("==========================")
        print(f"brand:{c['brand']}")
        print(f"model:{c['model']}")
        print(f"price:{c['price in lacks']}")
        print(f"fuel:{c['fuel']}")
elif car==2:
    print("============================")
    amount = int(input("Enter your budget in lacks:="))
    found = False
    for c in cars:
        if c["price in lacks"] <= amount:
            print(f"brand:{c['brand']}")
            print(f"model:{c['model']}")
            print(f"price:{c['price in lacks']}")
            print(f"fuel:{c['fuel']}")
            found = True
            print("============================")

    if not found:
        print("Sorry! no car available")


elif car == 3:
    model1 = input("Enter first car model: ").strip()
    model2 = input("Enter second car model: ").strip()

    car1 = None
    car2 = None

    for c in cars:
        if c["model"].lower() == model1.lower():
            car1 = c

        if c["model"].lower() == model2.lower():
            car2 = c

    if car1 is None:
        print("First car not found!")

    elif car2 is None:
        print("Second car not found!")

    else:
        print("\n===== CAR COMPARISON =====")

        print("\nFIRST CAR")
        print(f"Brand: {car1['brand']}")
        print(f"Model: {car1['model']}")
        print(f"Price: {car1['price in lacks']} lakhs")
        print(f"Fuel: {car1['fuel']}")

        print("\nSECOND CAR")
        print(f"Brand: {car2['brand']}")
        print(f"Model: {car2['model']}")
        print(f"Price: {car2['price in lacks']} lakhs")
        print(f"Fuel: {car2['fuel']}")

        print("\n===== RESULT =====")

        if car1["price in lacks"] < car2["price in lacks"]:
            print(f"{car1['model']} is cheaper.")

        elif car2["price in lacks"] < car1["price in lacks"]:
            print(f"{car2['model']} is cheaper.")

        else:
            print("Both cars have the same price.")
