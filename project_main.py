import sys
from PyQt5.QtWidgets import QPushButton, QHBoxLayout, QVBoxLayout, QWidget

from PyQt5.QtGui import *
from PyQt5.QtCore import Qt, QCoreApplication, QSize, QTimer
from PyQt5.QtWidgets import QApplication, QGraphicsView, QGraphicsScene, QGraphicsEllipseItem, QGraphicsRectItem
from player import Player, Player_Testing


class Goal(QGraphicsEllipseItem):  # class that creates a Graphics Ellipse Item which functions as the goal of the game
    def __init__(self, x, y, r):
        super().__init__(0, 0, r, r)
        self.setPos(x, y)
        self.setBrush(Qt.yellow)


class Obsatcle(QGraphicsRectItem):  # class creates a GraphicsRectItem which functions as the platforms in the game
    def __init__(self, x, y, w, h):
        super().__init__(0, 0, w, h)
        self.setPos(x, y)
        self.setBrush(Qt.red)


class Game(QGraphicsView, QWidget, QGraphicsEllipseItem):  # main class that handles most of the game

    def __init__(self):
        super().__init__()
        self.scene = QGraphicsScene()

        self.setScene(self.scene)
        self.setSceneRect(0, 0, 860, 630)
        self.setFixedSize(900, 670)
        self.setBackgroundBrush(QColor('menu_backround.png'))
        self.widgets = {"play_button": [], "quit_button": [], "back_button": [], "restart_button": [], "play_again": []}
        self.hbox = QHBoxLayout()
        self.vbox = QVBoxLayout()

        # coordinates and radius for the player ellipse item
        self.x = 50
        self.y = 400
        self.r = 40

        self.platforms = []

        self.triplejump = 0

        # timer for the update loop which makes the gravity work
        self.timer = QTimer(self)
        self.timer.setSingleShot(False)
        self.timer.setInterval(10)
        self.timer.timeout.connect(self.gravity)
        self.timer.start()

        # width and heigth variables for the platform rect items
        self.widgth = 150
        self.heigth = 30

        # coordinates and radius for the goal ellipse item
        self.goal_x = 710
        self.goal_y = 55
        self.goal_r = 40

        # state variable that changes to True when the play button is clicked. False at first so nothing starts
        # starts happening before it's supposed to
        self.game_started = False

        self.frame1()

    def frame1(self):  # frames 1-5 are the different screens of the game ie. the main menu the winning screen etc.

        self.x = 50
        self.y = 400
        self.quit_button = QPushButton('')
        self.quit_button.setFixedSize(276, 156)
        self.quit_button.setIcon(QIcon("quit_button.png"))
        self.quit_button.setIconSize(QSize(276, 156))

        self.quit_button.clicked.connect(QCoreApplication.instance().quit)

        self.widgets["quit_button"].append(self.quit_button)

        self.play_button = QPushButton('')

        self.play_button.setFixedSize(276, 156)
        self.play_button.setIcon(QIcon("start_button.png"))
        self.play_button.setIconSize(QSize(276, 156))

        self.play_button.clicked.connect(self.start_game)

        self.widgets["play_button"].append(self.play_button)

        self.hbox.addWidget(self.hbox.addWidget(self.widgets["quit_button"][-1]))
        self.hbox.addWidget(self.hbox.addWidget(self.widgets["play_button"][-1]))
        self.vbox.addLayout(self.hbox)
        self.setLayout(self.vbox)

    def frame2(self):

        self.back_button = QPushButton('')

        self.back_button.setFixedSize(276, 156)
        self.back_button.setIcon(QIcon("back2menu.png"))
        self.back_button.setIconSize(QSize(276, 156))

        self.object = self.back_button.clicked.connect(self.to_mainmenu)
        self.widgets["back_button"].append(self.back_button)

        self.hbox.addWidget(self.hbox.addWidget(self.widgets["back_button"][-1]))
        self.vbox.addLayout(self.hbox)
        self.setLayout(self.vbox)

    def frame3(self):

        self.x = 50
        self.y = 400

        self.player = Player(self.x, self.y, self.r)
        self.scene.addItem(self.player)
        self.wall1 = Obsatcle(-20, 450, self.widgth, self.heigth)
        self.wall1_coords = [-20, 450, self.widgth, self.heigth]
        self.platforms.append(self.wall1_coords)
        self.scene.addItem(self.wall1)

        self.wall2 = Obsatcle(200, 300, self.widgth, self.heigth)
        self.wall2_coords = [200, 300, self.widgth, self.heigth]
        self.platforms.append(self.wall2_coords)
        self.scene.addItem(self.wall2)

        self.wall3 = Obsatcle(400, 200, self.widgth, self.heigth)
        self.wall3_coords = [400, 200, self.widgth, self.heigth]
        self.platforms.append(self.wall3_coords)
        self.scene.addItem(self.wall3)

        self.wall4 = Obsatcle(600, 100, self.widgth, self.heigth)
        self.wall4_coords = [600, 100, self.widgth, self.heigth]
        self.platforms.append(self.wall4_coords)
        self.scene.addItem(self.wall4)

        self.goal = Goal(710, 55, 40)
        self.scene.addItem(self.goal)

        self.game_started = True

    def frame4(self):
        self.scene.clear()

        self.restart_button = QPushButton('')
        self.restart_button.setFixedSize(276, 156)
        self.restart_button.setIcon(QIcon("restart_button.png"))
        self.restart_button.setIconSize(QSize(276, 156))
        self.restart_button.clicked.connect(self.start_game)

        self.widgets["restart_button"].append(self.restart_button)

        self.quit_button = QPushButton('')
        self.quit_button.setFixedSize(276, 156)
        self.quit_button.setIcon(QIcon("quit_button.png"))
        self.quit_button.setIconSize(QSize(276, 156))

        self.quit_button.clicked.connect(QCoreApplication.instance().quit)

        self.widgets["quit_button"].append(self.quit_button)

        self.hbox.addWidget(self.hbox.addWidget(self.widgets["quit_button"][-1]))
        self.hbox.addWidget(self.hbox.addWidget(self.widgets["restart_button"][-1]))
        self.vbox.addLayout(self.hbox)
        self.setLayout(self.vbox)

    def frame5(self):

        self.scene.clear()
        self.play_again = QPushButton('')
        self.play_again.setFixedSize(276, 156)
        self.play_again.setIcon(QIcon("play_again.png"))
        self.play_again.setIconSize(QSize(276, 156))
        self.play_again.clicked.connect(self.start_game)

        self.widgets["play_again"].append(self.play_again)

        self.quit_button = QPushButton('')
        self.quit_button.setFixedSize(276, 156)
        self.quit_button.setIcon(QIcon("quit_button.png"))
        self.quit_button.setIconSize(QSize(276, 156))

        self.quit_button.clicked.connect(QCoreApplication.instance().quit)

        self.widgets["quit_button"].append(self.quit_button)

        self.hbox.addWidget(self.hbox.addWidget(self.widgets["quit_button"][-1]))
        self.hbox.addWidget(self.hbox.addWidget(self.widgets["play_again"][-1]))
        self.vbox.addLayout(self.hbox)
        self.setLayout(self.vbox)

    def to_mainmenu(self):  # method that is called when the program needs to go back to the main menu (frame1)

        self.clear_widgets()
        self.frame1()

    def clear_widgets(self):
        for widget in self.widgets:
            if self.widgets[widget]:
                self.widgets[widget][-1].hide()
            for i in range(0, len(self.widgets[widget])):
                self.widgets[widget].pop()

    def start_game(self):  # method that is called to go the playable game screen (frame3)

        self.clear_widgets()
        self.frame3()

    def keyPressEvent(self, event):  # this method handles all the controls for the game

        if event.key() == Qt.Key_Escape:
            self.scene.clear()
            self.frame1()

        elif event.key() == Qt.Key_R:
            current_pos = self.get_player_position()
            print(current_pos)

        elif event.key() == Qt.Key_A:
            self.scene.clear()
            if self.x > -20:
                self.x += -10

            self.add_platforms()
            self.add_goal()

        elif event.key() == Qt.Key_W:
            self.scene.clear()
            if self.y > -20 and self.triplejump > 0:
                self.y += -100
                self.triplejump -= 1

            self.add_platforms()
            self.add_goal()

        elif event.key() == Qt.Key_D:
            self.scene.clear()
            if self.x < 840:
                self.x += +10

            self.add_platforms()
            self.add_goal()

        elif event.key() == Qt.Key_Space:
            self.scene.clear()
            if event.key() == Qt.Key_Space:
                self.jump = True
            self.add_platforms()
            self.add_goal()

        elif not state:
            if event.key() == Qt.Key_S:
                self.scene.clear()
                if self.y < 610:
                    self.y += +10
                if self.winning():
                    self.frame5()
                else:
                    self.add_platforms()
                    self.add_goal()

    def add_platforms(self):  # this method is called whenever the platforms need to be added to the scene and also
        # checks if player item is colliding with the added platforms
        i = 0
        j = 0
        for i in range(len(self.platforms)):
            for j in range(len(self.platforms[i])):
                j = 0
                self.seina = Obsatcle(self.platforms[i][j], self.platforms[i][j + 1], self.platforms[i][j + 2],
                                      self.platforms[i][j + 3])
                self.scene.addItem(self.seina)
                self.player = Player(self.x, self.y, self.r)
                self.scene.addItem(self.player)

                state = self.player.collidesWithItem(self.seina)
                if state:
                    self.triplejump = 2
                    self.scene.clear()
                    self.y += -1
                    self.add_platforms()

    def add_goal(self):  # this method simply adds the goal Item to the desired coordinates in the game
        self.goal = Goal(self.goal_x, self.goal_y, self.goal_r)
        self.scene.addItem(self.goal)

    def gravity(self):
        if self.game_started:
            if self.y < 610:
                self.scene.clear()
                self.y += 1
                self.add_platforms()
                self.add_goal()

            if self.y == 610:
                self.y = 400
                self.x = 50
                self.frame4()

    def winning(self):  # this method checks wether the game is won or not
        self.scene.clear()
        self.player = Player(self.x, self.y, self.r)
        self.scene.addItem(self.player)
        self.add_platforms()
        self.add_goal()
        if self.player.collidesWithItem(self.goal):
            return True
        else:
            return False

    def get_player_position(self):
        return self.player.pos()


# These lines start the program
state = False  # Global state variable defaults to False and changes to True when the player is on a surface
app = QApplication(sys.argv)
time = QTimer()
view = Game()
view.show()
sys.exit(app.exec_())
