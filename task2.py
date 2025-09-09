import random
print("Welcome to the number Guessing Game")
Secret=random.randint(1,100)
attemp=0
while True:
    Guess=int(input("Enter your choice:"))
    attemp+=1

    if Guess < Secret:
        print("Too low")
    elif Guess > Secret:
        print("Too high")
    else:
        print(f"corect number{Secret}")
        print(f"congratulation you find it in :{attemp} attempts.")
        break