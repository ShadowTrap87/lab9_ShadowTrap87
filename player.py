""" 
Program Name: Match Coins Game - Player Class
Author: Kennett Aguilar-Zaldana
Purpose: Defines the Player class for the game. All players have 
a name, a wallet of coins, and a Coin to toss.
Starter Code: None
Date: 03/14/26
"""

from coin import Coin

class Player:
    def __init__(self, name):
        """Initializes a Player with a name, a wallet of 20 coins
        and a personal Coin to toss

        Args:
            name (str): Name of player
        """
        self.__name = name
        self.__wallet = 20
        self.__coin = Coin()

    def toss_coin(self):
        """Flips player's coin and updates its side
        """
        self.__coin.toss()
    
    def get_coin_side(self):
        """Gets the side of the player's coin

        Returns:
            str: 'Heads' or 'Tails'
        """
        return self.__coin.get_sideup()
    
    def win_coin(self):
        """Adds 1 coin to player's wallet
        """
        self.__wallet += 1

    def lose_coin(self):
        """Subtracts 1 coin to player's wallet
        """
        self.__wallet -= 1

    def get_wallet(self):
        """Gets the player's current number of coins in wallet

        Returns:
            int: Number of coins the player has
        """
        return self.__wallet
    
    def get_name(self):
        """Gets name of player

        Returns:
            str: Name of player
        """
        return self.__name