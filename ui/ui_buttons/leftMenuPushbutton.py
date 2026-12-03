from PySide6.QtGui import QPaintEvent

from qt_core import *

from pathlib import Path

class LeftPushButton(QPushButton):
    def __init__(self, text: str, is_active: bool=False, icon_file: str='', icon_height: int=32, icon_width: int=32, icon_color = '#FAF2FF'):
        super().__init__()

        self.isActive = is_active
        self.iconHeight = icon_height
        self.iconWidth = icon_width
        self.iconFile = icon_file
        self.iconColor = icon_color

        self.setText(text)
        self.setMaximumHeight(72)
        self.setMinimumHeight(72)
        self.setCursor(Qt.CursorShape.PointingHandCursor) # define o mouse como mão apontando o dedo para indicar que o botão é clicavel

        if icon_file:
            icons_directory = Path(__file__).resolve().parents[2] / 'colors' / 'icons'
            icon_path = icons_directory / icon_file
            self.icon_PixMap = QPixmap(icon_path) # caminho icone (ICONE)   

    # paintEvent modifica como button é criado
    def paintEvent(self, event):
        super().paintEvent(event) # garante que button seja criado normalmente
        painter = QPainter(self) # criando painter
        painter.setRenderHint(QPainter.RenderHint.Antialiasing) # Antialising
        painter.setPen(Qt.PenStyle.NoPen) # sem contorno

        icon_x = (90 - self.iconWidth) // 2 # posição x do icone 
        icon_y = (self.maximumHeight() - 32) // 2 # posição y do icone 
        painter.drawPixmap(icon_x,icon_y,self.iconWidth,self.iconHeight, self.icon_PixMap) # desenha icone posição x,y tamanhoH e tamanhoW