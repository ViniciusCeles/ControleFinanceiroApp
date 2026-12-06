from qt_core import *
from colors.styles import dark_style
from datetime import datetime

#Formulário gastos (adicionar, editar, sair)
class SpentForm(QDialog):
    def __init__(self, parent= None):
        super().__init__(parent)
        self.setFixedSize(387,219)
        self.configForm()
        self.setStyleSheet(dark_style)

    def configForm(self):
        self.mainLayout = QVBoxLayout(self)
        self.mainLayout.setSpacing(0)
        self.mainLayout.setContentsMargins(0,0,0,0)

        #TituloFrame
        self.titleBar = QFrame()
        self.titleBar.setObjectName('spentFormTitle')
        self.titleBar.setFixedHeight(39)

        #Titulo
        self.titleBarText = QLabel('MENU GASTOS')
        self.titleBarText.setObjectName('spentFormTitle')
        self.titleBarText.setFixedSize(387,39)

        #ButtonsFrame e Layout
        self.buttonsFrame = QFrame()
        self.buttonsFrame.setObjectName('buttonsSpendFrame')
        self.buttonsFrameLayout = QVBoxLayout(self.buttonsFrame)

        #Buttons
        self.addSpendButton = QPushButton('Adicionar gasto')
        self.addSpendButton.setFixedSize(142,30)
        self.editSpendButton = QPushButton('Editar gasto')
        self.editSpendButton.setFixedSize(142,30)
        self.exitButton = QPushButton('Cancelar')
        self.exitButton.setFixedSize(142,30)
        self.buttonsFrameLayout.addWidget(self.addSpendButton, alignment=Qt.AlignmentFlag.AlignHCenter)
        self.buttonsFrameLayout.addWidget(self.editSpendButton, alignment=Qt.AlignmentFlag.AlignHCenter)
        self.buttonsFrameLayout.addWidget(self.exitButton, alignment=Qt.AlignmentFlag.AlignHCenter)

        #Add widgets
        self.mainLayout.addWidget(self.titleBarText)
        self.mainLayout.addWidget(self.buttonsFrame)

        #Função addSpendButton
        self.addSpendButton.clicked.connect(self.openAddSpend)

        #Função exitButton
        self.exitButton.clicked.connect(self.closeSpentForm)

    def closeSpentForm(self):
        self.close()

    def openAddSpend(self):
        add_spend_form = AddSpentForm(self)
        self.close()
        add_spend_form.exec()

#Formulario adicionar gasto
class AddSpentForm(QDialog):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setFixedSize(387, 219)
        self.setWindowTitle('Adicionar gasto')
        self.configForm()
        self.setStyleSheet(dark_style)

    def configForm(self):
        self.mainLayout = QVBoxLayout(self)
        self.mainLayout.setContentsMargins(0,0,0,0)
        self.mainLayout.setSpacing(0)
        
        #Titulo
        self.titleText = QLabel("ADICIONAR GASTO")
        self.titleText.setObjectName('addSpentTitleBar')
        self.titleText.setFixedSize(387,39)

        #ButtonsFrame e Layout
        self.buttonsFrame = QFrame()
        self.buttonsFrame.setObjectName('buttonsAddSpendFrame')
        self.buttonsFrameLayout = QHBoxLayout(self.buttonsFrame)
        self.buttonsFrameLayout.setContentsMargins(42,10,42,10)
        self.buttonsFrameLayout.setSpacing(42)

        self.formButtonsLayout = QGridLayout()
        self.formButtonsLayout.setContentsMargins(0,0,0,0)
        self.formButtonsLayout.setVerticalSpacing(10)
        self.formButtonsLayout.setHorizontalSpacing(0)

        self.spendName = QLabel('Nome: ')
        self.spendNameInput = QLineEdit()

        self.spendValue = QLabel('Valor: ')
        self.spendValueInput = QDoubleSpinBox()
        self.spendValueInput.setPrefix('R$ ')
        self.spendValueInput.setDecimals(2)
        self.spendValueInput.setMaximum(99999999999.99)

        self.spendCategory = QLabel('Categoria: ')
        self.spendCategoryInput = QComboBox()
        self.spendCategoryInput.addItems(
            ['Casa', 
             'Entretenimento', 
             'Fatura', 
             'Comida',
             'Sarah',
             'Paloma',
             'Transporte',
             'Outros'
            ]
        )

        today = datetime.today()
        self.spendDate = QLabel('Data: ')
        self.spendDateInput = QDateEdit()
        self.spendDateInput.setMinimumDate(QDate(1999,1,1))
        self.spendDateInput.setDate(QDate(today))
        self.spendDateInput.setCalendarPopup(True)
        self.spendDateInput.setDisplayFormat("dd/MM/yyyy")

        spendform = [
            (self.spendName, self.spendNameInput),
            (self.spendValue, self.spendValueInput),
            (self.spendCategory, self.spendCategoryInput),
            (self.spendDate, self.spendDateInput)
        ]

        for row, (spendTitle, spendInput) in enumerate(spendform):
            spendTitle.setFixedSize(86,30)
            spendInput.setFixedSize(86,30)
            spendTitle.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            self.formButtonsLayout.addWidget(spendTitle, row, 0)
            self.formButtonsLayout.addWidget(spendInput, row, 1)
        
        self.buttonsFrameLayout.addLayout(self.formButtonsLayout)

        self.sendButton = QPushButton('Enviar')
        self.sendButton.setFixedSize(86,30)
        
        self.cancelButton = QPushButton('Cancelar')
        self.cancelButton.setFixedSize(86,30)
        self.cancelButton.clicked.connect(self.closeAddSpentForm)
        
        self.sendButtonLayout = QVBoxLayout()
        self.sendButtonLayout.setSpacing(12)
        self.sendButtonLayout.addStretch(1)
        self.sendButtonLayout.addWidget(self.sendButton)
        self.sendButtonLayout.addWidget(self.cancelButton)
        self.sendButtonLayout.addStretch(1)

        self.buttonsFrameLayout.addLayout(self.sendButtonLayout)

        self.mainLayout.addWidget(self.titleText)
        self.mainLayout.addWidget(self.buttonsFrame)

    def closeAddSpentForm(self):
        self.close()