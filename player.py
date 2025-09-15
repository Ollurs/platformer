from PyQt5.QtWidgets import QGraphicsEllipseItem
from PyQt5.QtCore import Qt


class Player(QGraphicsEllipseItem):  # class creates a GraphicsEllipseItem which functions as the player of the game
    def __init__(self, x, y, r):

        super().__init__(0, 0, r, r)
        self.setPos(x, y)
        self.setBrush(Qt.blue)

    def testing(self, test_x, test_y):

        self.test_x = test_x
        self.test_y = test_y

        self.position = Player_Testing(self.test_x, self.test_y, 40)


class Player_Testing(Player):
    def __init__(self, x, y, r):
        super().__init__(x, y, r)
        self.player_to_test = Player(409, 50, 40)

        self.test_pos = self.get_test_pos()

    def get_test_pos(self):
        return self.player_to_test.pos()
