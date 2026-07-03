raining = input("Is it raining now? (yes/no) ")

if raining.strip().lower() =="yes":
    chance = input("Are you going to be outside for >10 minutes? ")
    if chance.strip().lower() =="yes":
        print("Take an Umbrella.")
    elif chance.strip().lower() =="no":
        print("Don't take an Umbrella.")
    else:
        print("Type only yes or no")
elif raining.strip().lower() =="no":
    chance2 = input("Is the chance of rain >50% today? ")
    if chance2.strip().lower() == "yes":
        print("COMPLAIN ABOUT THE UNPREDICTABLE WEATHER.")
        chance3 = input("Are you going to be outside for >10 minutes? ")
        if chance3.strip().lower() =="yes":
            print("Take an umbrella.")
        elif chance3 =="no":
            print("Don't take an Umbrella.")
        else:
            print("Type only yes or no ")
    else:
        print("Don't take an Umbrella.")
else:
    print("Type only yes or no ")