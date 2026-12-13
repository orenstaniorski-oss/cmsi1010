# ----------------------------------------------------------------------
# This is the file poker_game.py
#
# In this file, you will write a program that repeatedly prompts the user
# for a number of players in a poker game, then, if the input is valid,
# deals each player a 5-card hand then prints each hand and its poker
# classification.
#
# As in previous assignments, allow an input of "bye" or "exit" (after
# stripping and lowercasing the user's input) to quit the program.
#
# You will be graded on how carefully you handle invalid input. Your
# program should not crash or raise an exception if the user enters
# something that is not a valid number of players, or if the user
# enters a number of players that is not between 2 and 10. Instead,
# your program should print an error message and prompt the user again
# for a valid number of players.
#
# Remove ALL of the existing comments in this file prior to submission.
# You can, and should, add your own comments, but please remove all the
# comments that are here now.
#
# Remember that for this assignment, you will also be creating a module
# for cards in cards.py. You will have to figure out the import
# statement to use in this file to import the functions and classes
# you need from that module.
#
# Here is an example run:
#
# Enter the number of players(2-10): 10
# 9♦ 6♠ 5♥ 9♠ A♠ is a One Pair
# 6♦ 7♠ 5♦ Q♠ 2♠ is a High Card
# 2♥ 8♥ 4♥ 4♦ 3♣ is a One Pair
# K♥ 3♥ 10♠ J♦ 10♥ is a One Pair
# K♠ J♥ 4♣ 8♠ 7♦ is a High Card
# 6♣ 6♥ A♣ A♦ 3♦ is a Two Pair
# Q♣ A♥ J♠ K♦ 9♣ is a High Card
# 9♥ Q♦ 8♣ 7♣ 7♥ is a One Pair
# 5♣ 2♦ 10♦ K♣ 4♠ is a High Card
# 2♣ 8♦ J♣ 10♣ 5♠ is a High Card
#
# Enter the number of players(2-10): bye
# ----------------------------------------------------------------------
import cards

while True:
    try:
        p = input("How many players are there? ")
        if p.strip().lower() in ["bye","exit"]:
            break
        p = int(p)
        if p > 10 or p < 2:
            raise ValueError()
        hands = cards.deal(p,5)
        for hand in hands:
            cards_text = " ".join(str(card) for card in hand)
            print(f"{cards_text} is a {cards.poker_classification(hand)}")
    except ValueError:
        print("Must have between 2 and 10 players")

    
    
