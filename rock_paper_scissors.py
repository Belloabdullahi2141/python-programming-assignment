# rock_paper_scissors.py - Client 19
import random

def start_game():
    print("🧪🧪🧪🧪🧪")
    print("Welcome to the Rock, Paper, Scissors Game!")
    print("🧪🧪🧪🧪🧪")
    
    options_list = ["rock", "paper", "scissors"]
    
    while True:
        # Accept student friendly keyboard inputs
        chosen_option = input("Choose rock, paper, or scissors (or enter 'stop' to close): ").strip().lower()
        
        if chosen_option == 'stop':
            print("Game terminated. Thank you for playing!")
            break
            
        if chosen_option not in options_list:
            print("Selection error. Please check your spelling and try again.\n")
            continue
            
        # Let the computer make a choice
        computer_pick = random.choice(options_list)
        print("Your Selection: " + chosen_option)
        print("Computer Selection: " + computer_pick)
        
        # Simple logical checks to determine game outcomes
        if chosen_option == computer_pick:
            print("Result: This round is a draw match!")
        elif (chosen_option == "rock" and computer_pick == "scissors") or \
             (chosen_option == "scissors" and computer_pick == "paper") or \
             (chosen_option == "paper" and computer_pick == "rock"):
            print("Result: Excellent! You beat the computer!")
        else:
            print("Result: The computer wins this round.")
        print("🧪🧪🧪🧪🧪\n")

if __name__ == '__main__':
    start_game()
