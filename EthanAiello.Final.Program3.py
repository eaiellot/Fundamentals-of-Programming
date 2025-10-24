#Ethan Aiello
#12/8/24

import random



def main():
    
    counter = 0
    comp_score = 0
    player_score = 0
    ties = 0
    print("Let's Play Rock, Paper, Scissors! - made by Ethan Aiello on 12/8/24")
    print()
    print("Rules: rock crushes scissors, paper covers rock, scissors cut paper")
    print()
    player = input("What's your name? ") #get name
    print()
    rounds = int(input("How many rounds would you like to play? ")) #get amount of rounds
    while counter < rounds:

        counter += 1
        print()
        print("Round",counter) #display round number
        
        
        player_choice = input("Pick rock, paper, or scissors: ") #get player choice
        player_word = player_choice.lower() #make player choice lowercase

        comp_choice = random.randint(1, 3) #get computer choice
        

        if comp_choice == 1 and player_word == "rock": #rock/rock
            print("You both chose rock, it's a draw!")
            ties += 1
        elif comp_choice == 1 and player_word == "paper": #rock/paper
            print("Paper covers rock, you win",player,"!")
            player_score +=1
        elif comp_choice == 1 and player_word == "scissors": #rock/scissors
            print("Rock crushes scissors, Computer wins!")
            comp_score +=1
        elif comp_choice == 2 and player_word == "paper": #paper/paper
            print("You both chose paper, it's a draw!")
            ties += 1
        elif comp_choice == 2 and player_word == "rock": #paper/rock
            print("Paper covers rock, Computer wins!")
            comp_score +=1
        elif comp_choice == 2 and player_word == "scissors": #paper/scissors
            print("Scissors cut paper, you win",player,"!")
            player_score +=1
        elif comp_choice == 3 and player_word == "scissors": #scissors/scissors
            print("You both chose scissors, it's a draw!")
            ties += 1
        elif comp_choice == 3 and player_word == "rock": #scissors/rock
            print("Rock crushes scissors, you win",player,"!")
            player_score +=1
        elif comp_choice == 3 and player_word == "paper": #scissors/paper
            print("Scissors cut paper, Computer wins!")
            comp_score +=1
        else:
            print("An error has occured")
        
        print()
        print(player,"wins:",player_score," Computer wins:",comp_score," Ties:",ties) #displays score

    print()
    print("Game over, thanks for playing",player)


if __name__ == "__main__":
    main()
