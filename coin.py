"""
Program Name: Match Coins Game - Coin Class
Author: Kennett Aguilar-Zaldana
Purpose: Defines the Coin class, which a single coin is toss, either
heads or tails
Starter Code: None
Date: 03/14/26
"""

import random

class Coin:
    def __init__(self):
        """Initializes coin with Heads as the defult side.
        """
        self.__sideup = 'Heads'

    def toss(self):
        """Randomly sets the coin to either Heads or Tails.
        """
        if random.randint(0, 1) == 0:
            self.__sideup = 'Heads'
        else:
            self.__sideup = 'Tails'

    def get_sideup(self):
        """After being tossed it returns the current side of the coin.

        Returns:
            str: 'Heads' or 'Tails'
        """
        return self.__sideup