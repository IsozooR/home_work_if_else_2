try:
    answer = int(input("Enter a number from 1 to 5: "))
    if answer == 1:
        print("You entered a number one")
    elif answer == 2:
        print("You entered a number two")
    elif answer == 3:
        print("You entered a number three")
    elif answer == 4:
        print("You entered a number four")
    elif answer == 5:
        print("You entered a number five")
    else:
        print("You entered a wrong number")
except ValueError:
    print("Mistake. You didn't enter a number.")
finally:
    print("The program is done.")