print("Select your ride: (1) Car (2) Bike")
choice = int(input("Enter your choice: "))
if choice == 1:
    print("What type of car? (1) Sedan (2) Nios")
    choice1 = int(input("Enter your choice for your car: "))
    if choice1 == 1:
        print("You have selected Sedan")
    else:
        print("You have selected Nios")
elif choice == 2:
    print("What type of bike? (1) Scooty (2) Scooter")
    choice2 = int(input("Enter your choice for your bike: "))
    if choice2 == 1:
        print("You have selected Scooty")
    else:
        print("You have selected Scooter")
else:
    print("You have selected wrong choice")