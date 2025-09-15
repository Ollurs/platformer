import unittest
from player import Player, Player_Testing
from PyQt5.QtWidgets import QGraphicsEllipseItem
from PyQt5.QtCore import Qt

class Position_error(Exception):

    def __init__(self, error_message):
        self.error_message = error_message

class PositionTest(unittest.TestCase):

    def test_start_position(self):
        position_to_test = [409, 50 , 40]

        self.player = Player(position_to_test[0], position_to_test[1], position_to_test[2])
        self.player_testing = Player_Testing(position_to_test[0], position_to_test[1], position_to_test[2])
        self.actualPos = self.player_testing.get_test_pos()
        self.test_position = self.player.pos()
        try:
            self.assertEqual(self.test_position, self.actualPos)
        except:
            raise Position_error('Player position was wrong')



