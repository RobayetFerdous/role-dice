import random

x="y"

while x=="y":
    number=random.randint(1, 6)
    if number == 1:
        print(1)
    elif number == 2:
        print(2)
    elif number == 3:
        print(3)
    elif number == 4:
        print(4)
    elif number == 5:
        print(5)
    else:
        print(6)

    x = input("Do you want to play again? (y/n)")