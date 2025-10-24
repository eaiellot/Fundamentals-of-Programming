#!/usr/bin/env python3
#Ethan Aiello
#10/4/2024

import random

LIMIT = 100 #change limit to 100

def display_title():
    print("Guess the number! - Ethan Aiello")

def play_game():
    number = random.randint(1, LIMIT)
    print(f"I'm thinking of a number from 1 to {LIMIT}\n")
    count = 1
    while (guess := int(input("Your guess: "))) != number:
        if 1 <= guess < number: #the 1 <= makes sure number isn't less than 1
            print("Too low.")
            count += 1
        elif LIMIT >= guess > number: #the LIMIT >= makes sure number isn't greater than LIMIT
            print("Too high.")
            count += 1
        elif 1 > guess: #check if below 1
            print("Guess must be between 1 and", LIMIT)
        elif guess > LIMIT: #check if above LIMIT
            print("Guess must be between 1 and", LIMIT)
    print(f"You guessed it in {count} tries.\n")
    
def main():
    display_title()
    again = "y"
    while again.lower() == "y":
        play_game()
        again = input("Would you like to play again? (y/n): ")
        print()
    print("Bye!")

# if started as the main module, call the main() function
if __name__ == "__main__":
    main()
