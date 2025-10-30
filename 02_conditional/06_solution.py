kilometer = float(input("Enter distance in kilometers: "))
if kilometer <3:
    print("You can walk")
elif kilometer >=3 and kilometer <16:
        print("You can use bike")
elif kilometer >15 and kilometer <60:
    print("You should use a car")
else:
    print("Ghar beth")
