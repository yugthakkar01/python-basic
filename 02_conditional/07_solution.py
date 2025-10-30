order_size = input("Enter the order size (small/medium/large): ")
extra_shot = input("Do you want an extra shot? (yes/no): ")

if extra_shot == "yes":
    coffee = order_size + " coffee with extra shot"
else:
    coffee = order_size + " coffee without extra shot"

print("You have ordered a", coffee)

