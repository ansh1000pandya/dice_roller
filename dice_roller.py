import random
print("Welcome  to Dice roller game " )

while True:
    roll = random.randint(1,6)
    print("You rolled:", roll)
    
    choice = input("Roll again? (y/n): ").lower()
    
    
    if choice != "y":
        print("Thanks for playing!")
        break
    
        