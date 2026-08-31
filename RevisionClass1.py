print("Welcome to ride builder!")
print("Pick your vehicle!")
print("1 - Bike")
print("2 - Car")
choice=int(input("Enter 1 or 2: "))
if choice==1:
    print("Step 2: Pick your type!")
    print("1 - Scooty")
    print("2 - Mountain Bike")
    bike_type=int(input("Enter 1 or 2: "))
    if bike_type==1:
        print("You picked: Scooty")
        print("Top speed: 80 km/h")
        print("Best for: City Roads")
    else:
        print("You picked: Mountain bike")
        print("Top speed: 40 km/h")
        print("Best for: Off-road trails")

elif choice==2:
    print("Step 2: Pick your type!")
    print("1 - Lamborghini")
    print("2 - Ferrari")
    car_type=int(input("Enter 1 or 2: "))
    if car_type==1:
        print("You picked: Lamborghini")
        print("Top speed: 150 km/h")
        print("Best for: Normal Roads")
    else:
        print("You picked: Ferarri")
        print("Top speed: 200 km/h")
        print("Best for: Car racing")

print("That was not a valid choice")
print("Please enter 1 for bike and 2 for car")
    
print("Your custom ride is ready!")
print("Enjoy your ride!")