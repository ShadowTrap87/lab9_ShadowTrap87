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
        
        #Coin Toss
        print("\nTossing...")
        player1.toss_coin()
        player2.toss_coin()

        side1 = player1.get_coin_side()
        side2 = player2.get_coin_side()
        print(f"Player 1 tossed {side1}")
        print(f"Plater 2 tossed {side2}")

        #Round Winner
        if side1 == side2:
            player1.win_coin()
            player2.lose_coin()
            print("...It's a Match! Player 1 wins a coin.")
        else:
            player2.win_coin()
            player1.lose_coin()
            print("...No Match! Player 2 wins a coin.")
        
        #Wallet Display
        print(f"\n{player1.get_name()} has {player1.get_wallet()} coins.")
        print(f"\n{player2.get_name()} has {player2.get_wallet()} coins.")

        #Gameover
        if player1.get_wallet() == 0:
            print(f"\n{player1.get_name()} has ran out of coins! Game over")
            break
        if player2.get_wallet() == 0:
            print(f"\n{player2.get_name()} has run out of coins! Game over.")
            break
        
        #Play Again
        play = input("\nDo you want to toss the coins? (y/n): ")

        #Results
        print("\n--- Final Score ---")
        print(f"{player1.get_name()}: {player1.get_wallet()}")
        print(f"{player2.get_name()}: {player2.get_wallet()}")

        if player1.get_wallet() > player2.get_wallet():
            print(f"{player1.get_name()} wins!")
        elif player2.get_wallet() > player1.get_wallet():
            print(f"{player2.get_name()} wins!")
        else:
            print("It's a draw!")

main()