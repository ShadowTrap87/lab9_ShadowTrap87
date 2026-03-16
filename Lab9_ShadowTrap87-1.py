""" 
Program Name: Match Coins Game
Author: Kennett Aguilar-Zaldana
Purpose: Runs the Match Coins game by using the Coin and Player classes
Starter Code: None
Date: 03/15/26
"""

from player import Player

def main():
    #Game Setup
    print("--- Coin Match Game ---")

    player1 = Player("Player 1")
    player2 = Player("Player 2")

    print(f"{player1.get_name()} has {player1.get_wallet()} coins.")
    print(f"{player2.get_name()} has {player2.get_wallet()} coins.")

    play = input("\nDo you want to toss the coins? (y/n): ")
   
    #Game Loop
    while play.lower() == 'y':