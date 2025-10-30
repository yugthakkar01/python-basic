pet_type = input("Enter pet type:")
age = int(input("Enter pet age:"))
if pet_type == "dog":
    if age < 2:
        print("puppy food")
    else:
        print("invalid")
elif pet_type == "cat":
    if age > 5:
        print("senior cat food")
    else:
        print("invalid")
