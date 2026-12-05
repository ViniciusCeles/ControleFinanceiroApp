from qt_core import QDialog, QFrame, QVBoxLayout, QPushButton, QLabel

class SpentForm(QDialog):
    def __init__(self, parent= None):
        super().__init__(parent)
        self.setFixedSize(387,219)
        self.configForm()

    def configForm(self):
        self.mainLayout = QVBoxLayout(self)
        
        self.titleBar = QFrame()
        self.titleBar.setObjectName('spentTitleBar')
        self.titleBar.setFixedHeight(39)

        self.titleBarLayout = QVBoxLayout(self.titleBar)
        self.titleBarText = QLabel('MENU GASTOS')
        self.titleBarLayout.addWidget(self.titleBarText)
        
        self.buttonsFrame = QFrame()
        self.buttonsFrameLayout = QVBoxLayout(self.buttonsFrame)

        self.addSpendButton = QPushButton('Adicionar gasto')
        self.editSpendButton = QPushButton('Editar gasto')
        self.exitButton = QPushButton('Sair gasto')
        self.buttonsFrameLayout.addWidget(self.addSpendButton)
        self.buttonsFrameLayout.addWidget(self.editSpendButton)
        self.buttonsFrameLayout.addWidget(self.exitButton)

        self.mainLayout.addWidget(self.titleBar)
        self.mainLayout.addWidget(self.buttonsFrame)


