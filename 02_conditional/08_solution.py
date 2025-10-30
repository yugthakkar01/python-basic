password_checker=input("Enter password:")
if len(password_checker) <=6:
    print("weak password")
elif len(password_checker)>=6 and len(password_checker) <11:
    print("medium password")
else:
    print("strong password")
