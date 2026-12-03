import sys
from PySide6.QtWidgets import QMainWindow, QApplication
from ui.ui_mainWindow.uiMainWindow import UiMainWindow
from colors.styles import dark_style
from qt_core import *


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = UiMainWindow()
        self.ui.configMainWindow(self)
        self.ui.expandMenuButton.clicked.connect(self.expandMenu)

    def expandMenu(self):
        max_width = 270
        min_width = 90

        if self.ui.leftMenu.width() == min_width:
            new_width = max_width
            self.ui.expandMenuButton.isActive = True
            self.ui.expandMenuButton.setProperty('active', self.ui.expandMenuButton.isActive)
            self.ui.expandMenuButton.setStyleSheet(dark_style)

        else:
            new_width = min_width
            self.ui.expandMenuButton.isActive = False
            self.ui.expandMenuButton.setProperty('active', self.ui.expandMenuButton.isActive)
            self.ui.expandMenuButton.setStyleSheet(dark_style)

        self.leftMenuAnimation = QPropertyAnimation(self.ui.leftMenu, b"minimumWidth")
        self.leftMenuAnimation.setStartValue(self.ui.leftMenu.width())
        self.leftMenuAnimation.setEndValue(new_width)
        self.leftMenuAnimation.setDuration(500)
        self.leftMenuAnimation.setEasingCurve(QEasingCurve.Type.InOutSine)
        self.leftMenuAnimation.start()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()