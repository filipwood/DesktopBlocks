import sys
import cairo
import game
import renderer

from PySide6.QtCore import Qt, QTimer, QEvent
from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QPainter

class Overlay(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(16)
    def tick(self):
        game.update()
        self.update()
    def paintEvent(self, event):
        w = self.width()
        h = self.height()

        surface = cairo.ImageSurface(
            cairo.FORMAT_ARGB32, w, h
        )

        cr = cairo.Context(surface)
        renderer.render(cr)
        surface.flush()

        data = surface.get_data()

        image = QImage(
            data,
            w,
            h,
            surface.get_stride(),
            QImage.Format.Format_ARGB32_Premultiplied
        )

        painter = QPainter(self)

        painter.setCompositionMode(
            QPainter.CompositionMode.CompositionMode_Source
        )

        painter.drawImage(0, 0, image)
        painter.end()
    def keyPressEvent(self, event):
        key = event.key()

        if key == Qt.Key.Key_Escape:
            self.close()
            return

        if key == Qt.Key.Key_R:
            if not event.isAutoRepeat():
                game.restartGame()
            return

        if game.gameOver:
            return

        if key == Qt.Key.Key_Left:
            game.movingX = -1

        elif key == Qt.Key.Key_Right:
            game.movingX = 1

        elif key == Qt.Key.Key_Up:
            if not event.isAutoRepeat():
                game.rotatePiece(game.activePiece)

        elif key == Qt.Key.Key_Down:
            game.fastFall = True

        elif key == Qt.Key.Key_Space:
            if not event.isAutoRepeat():
                game.hardDrop(game.activePiece)

        elif key == Qt.Key.Key_F:
            if not event.isAutoRepeat():
                game.speedMulti = 3 if game.speedMulti == 1 else 1

        else:
            super().keyPressEvent(event)


    def keyReleaseEvent(self, event):
        if event.isAutoRepeat():
            return

        key = event.key()

        if key == Qt.Key.Key_Left and game.movingX == -1:
            game.movingX = 0

        elif key == Qt.Key.Key_Right and game.movingX == 1:
            game.movingX = 0

        elif key == Qt.Key.Key_Down:
            game.fastFall = False

        else:
            super().keyReleaseEvent(event)

    def changeEvent(self, event):
        super().changeEvent(event)

        if event.type() == QEvent.Type.ActivationChange:
            game.paused = not self.isActiveWindow()

            if game.paused:
                game.movingX = 0
                game.fastFall = False

            self.update()
def run():
    app = QApplication(sys.argv)

    win = Overlay()

    geometry = app.primaryScreen().geometry()
    win.setGeometry(geometry)

    game.setBoardSize(
        geometry.width(),
        geometry.height()
    )

    win.show()

    app.exec()