age=int(input("provide me a age:"))

day=input("provide me a day of the week:")

price=12 if age>=18 else 8

if day == "wednesday":
    price-=2

print("price for you is:",price)

