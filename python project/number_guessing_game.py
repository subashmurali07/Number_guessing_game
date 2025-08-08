import random
name=input("what is your name?")
def number_guessing_game():
    print("welcome to the Number Guessing Game!",name)
    print("I'm thinking of a number between 1 and 100.")

    number = random.randint(1,100)
    attempts = 5

    while attempts >0:
        guess=int(input("Enter a guess:"))
        
        if guess == number:
            print("Congratulations!",name,"You guessing the number!")
            break
        elif guess < number:
            print("too low!Try again.")
        else:
            print("Too high! Try again,")
            
        attempts -=1
        print(f"Attempts left: {attempts}")
        
    if attempts == 0:
        print(f"Game over, {name}! The correct number was: {number}")

if __name__ == "__main__":
    number_guessing_game()