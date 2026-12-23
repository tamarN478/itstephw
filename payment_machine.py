amount = 50

while amount > 0:
    print(f"გადასახდელია: {amount} ლარი")
    bill = int(input("მოათავსეთ კუპიურა (5, 10, 20): "))
    if bill == 5 or bill == 10 or bill == 20:
        amount -= bill
    else:
        print("შეიტანეთ ვალიდური კუპიურა.")

print(f"თქვენი ხურდა: {-amount} ლარი")
