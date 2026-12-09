from qt_core import *
from colors.styles import dark_style
from datetime import datetime
from typing import TYPE_CHECKING    

#Formulário gastos (adicionar, editar, sair)
class SpentForm(QDialog):
    def __init__(self, parent: QWidget):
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
        self.close()
        add_spend_form = AddSpentForm(self.parent()) #add_spend_form é criado pelo parent (MainWindow) #type: ignore
        
        if add_spend_form.exec() == QDialog.DialogCode.Accepted: #se addspendform status accepted (botão enviar)
            data = add_spend_form.getSpendData()
            self.parent().query.addSpent(self.parent().db, data)  #type: ignore

#Formulario adicionar gasto
class AddSpentForm(QDialog):
    def __init__(self, parent: QWidget):
        super().__init__(parent)
        self.setFixedSize(387, 219)
        self.setWindowTitle('Adicionar gasto')
        self.configForm()
        self.setStyleSheet(dark_style)

    def configForm(self):
        #mainLayout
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

        #Layout dos botões de Input
        self.formButtonsLayout = QGridLayout()
        self.formButtonsLayout.setContentsMargins(0,0,0,0)
        self.formButtonsLayout.setVerticalSpacing(10)
        self.formButtonsLayout.setHorizontalSpacing(0)

        #Botões de input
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
        self.spendDateInput.setMinimumDate(QDate(2000,1,1))
        self.spendDateInput.setDate(QDate(today))
        self.spendDateInput.setCalendarPopup(True)
        self.spendDateInput.setDisplayFormat("dd/MM/yyyy")

        spendform = [
            (self.spendName, self.spendNameInput),
            (self.spendValue, self.spendValueInput),
            (self.spendCategory, self.spendCategoryInput),
            (self.spendDate, self.spendDateInput)
        ]

        #adicionando inputs ao layout de inputs
        for row, (spendTitle, spendInput) in enumerate(spendform):
            spendTitle.setFixedSize(86,30)
            spendInput.setFixedSize(86,30)
            spendTitle.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            self.formButtonsLayout.addWidget(spendTitle, row, 0)
            self.formButtonsLayout.addWidget(spendInput, row, 1)
        
        #adicionando layout deinputs ao mainlayout
        self.buttonsFrameLayout.addLayout(self.formButtonsLayout)

        #botões enviar e cancelar
        self.sendButton = QPushButton('Enviar')
        self.sendButton.setFixedSize(86,30)

        #função botao enviar e tecla enter
        self.sendButton.clicked.connect(self.sendSpent)
        self.enterPressed.connect(self.sendSpent)
        
        self.cancelButton = QPushButton('Cancelar')
        self.cancelButton.setFixedSize(86,30)

        #função botao cancelar (fecha a janela)
        self.cancelButton.clicked.connect(self.closeAddSpentForm)

        #layout botões enviar e cancelar
        self.sendButtonLayout = QVBoxLayout()
        self.sendButtonLayout.setSpacing(12)
        self.sendButtonLayout.addStretch(1)
        self.sendButtonLayout.addWidget(self.sendButton)
        self.sendButtonLayout.addWidget(self.cancelButton)
        self.sendButtonLayout.addStretch(1)

        #adicionando layout enviar e cancelar ao layout de botões geral
        self.buttonsFrameLayout.addLayout(self.sendButtonLayout)

        #adiciona titulo e buttonsframe ao mainlayout
        self.mainLayout.addWidget(self.titleText)
        self.mainLayout.addWidget(self.buttonsFrame)

    #função fechar janela
    def closeAddSpentForm(self):
        self.reject()

    #funcao enviar (sendButton)
    def sendSpent(self): 
        data = self.getSpendData()
        if data["name"] == "":
            name_error = QMessageBox(self.parent()) #type: ignore
            name_error.setWindowTitle('Erro no nome do gasto')
            name_error.setIcon(QMessageBox.Icon.Warning)
            name_error.setText('O nome do gasto não pode ser vazio')
            name_error.setStandardButtons(QMessageBox.StandardButton.Ok)
            error = name_error.exec()
            if error -- QMessageBox.StandardButton.Ok:
                name_error.close()
        elif data["value"] <= 0:
            value_error = QMessageBox(self.parent()) #type: ignore
            value_error.setWindowTitle('Erro no valor do gasto')
            value_error.setIcon(QMessageBox.Icon.Warning)
            value_error.setText('O valor do gasto não pode ser menor ou igual a 0')
            value_error.setStandardButtons(QMessageBox.StandardButton.Ok)
            error = value_error.exec()
            if error -- QMessageBox.StandardButton.Ok:
                value_error.close()
        else:
            self.accept()

    #(armazena informações)
    def getSpendData(self):
        data = {
        "name": self.spendNameInput.text().strip(),
        "value": self.spendValueInput.value(),  
        "category": self.spendCategoryInput.currentText(),
        "date": self.spendDateInput.date().toString('yyyy-MM-dd'), #convertando para string (posso manipular isso depois)
        }

        return data

    # Configurando Signals Tecla Enter
    enterPressed = Signal()

    def keyPressEvent(self, event: QKeyEvent):
        pressed_key = event.key()
        KEYS = Qt.Key

        if pressed_key == KEYS.Key_Enter or pressed_key == KEYS.Key_Return:
            self.enterPressed.emit()
            return event.ignore()
        
        return super().keyPressEvent(event)