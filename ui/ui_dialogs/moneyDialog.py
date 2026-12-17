from qt_core import *
from colors.styles import dark_style
from datetime import datetime
import calendar
from PySide6.QtWidgets import QApplication, QMainWindow
import sys

#Formulário gastos (adicionar, editar, sair)
class MoneyForm(QDialog):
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
        self.titleBar.setObjectName('moneyFormTitle')
        self.titleBar.setFixedHeight(39)

        #Titulo
        self.titleBarText = QLabel('MENU ENTRADAS')
        self.titleBarText.setObjectName('moneyFormTitle')
        self.titleBarText.setFixedSize(387,39)

        #ButtonsFrame e Layout
        self.buttonsFrame = QFrame()
        self.buttonsFrame.setObjectName('buttonsMoneyFrame')
        self.buttonsFrameLayout = QVBoxLayout(self.buttonsFrame)
        self.buttonsFrameLayout.setSpacing(25)

        #Buttons
        self.addMoneyButton = QPushButton('Adicionar entrada')
        self.addMoneyButton.setFixedSize(142,30)
        self.exitButton = QPushButton('Cancelar')
        self.exitButton.setFixedSize(142,30)
        self.buttonsFrameLayout.addStretch()
        self.buttonsFrameLayout.addWidget(self.addMoneyButton, alignment=Qt.AlignmentFlag.AlignHCenter)
        self.buttonsFrameLayout.addWidget(self.exitButton, alignment=Qt.AlignmentFlag.AlignHCenter)
        self.buttonsFrameLayout.addStretch()

        #Add widgets
        self.mainLayout.addWidget(self.titleBarText)
        self.mainLayout.addWidget(self.buttonsFrame)

        #Função addMoneyButton
        self.addMoneyButton.clicked.connect(self.openAddMoney)

        #Função exitButton
        self.exitButton.clicked.connect(self.closeMoneyForm)

    def closeMoneyForm(self):
        self.close()

# MEXER AQUI @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    def openAddMoney(self):
        self.close()
        add_money_form = AddMoneyForm(self.parent()) #add_money_form é criado pelo parent (MainWindow) #type: ignore
        
        if add_money_form.exec() == QDialog.DialogCode.Accepted: #se addmoneyform status accepted (botão enviar)
            data = add_money_form.getMoneyData()
            self.parent().query.addMoney(self.parent().db, data)  #type: ignore

#Formulario adicionar gasto
class AddMoneyForm(QDialog):
    def __init__(self, parent: QWidget):
        super().__init__(parent)
        self.setFixedSize(387, 219)
        self.setWindowTitle('Adicionar entrada')
        self.configForm()
        self.setStyleSheet(dark_style)

    def configForm(self):
        #mainLayout
        self.mainLayout = QVBoxLayout(self)
        self.mainLayout.setContentsMargins(0,0,0,0)
        self.mainLayout.setSpacing(0)
        
        #Titulo
        self.titleText = QLabel("ADICIONAR ENTRADA")
        self.titleText.setObjectName('addMoneyTitleBar')
        self.titleText.setFixedSize(387,39)

        #ButtonsFrame e Layout
        self.buttonsFrame = QFrame()
        self.buttonsFrame.setObjectName('buttonsAddMoneyFrame')
        self.buttonsFrameLayout = QHBoxLayout(self.buttonsFrame)
        self.buttonsFrameLayout.setContentsMargins(42,5,42,5)
        self.buttonsFrameLayout.setSpacing(42)

        #Layout dos botões de Input
        self.formButtonsLayout = QGridLayout()
        self.formButtonsLayout.setContentsMargins(0,0,0,0)
        self.formButtonsLayout.setVerticalSpacing(4)
        self.formButtonsLayout.setHorizontalSpacing(0)

        #Botões de input
        self.startYear = QLabel('Ano de inicio: ')
        self.startYearInput = QSpinBox()
        self.startYearInput.setMinimum(2025)
        self.startYearInput.setMaximum(2036)
        self.startYearInput.valueChanged.connect(self.update_end_year)

        self.endYear = QLabel('Ano de fim: ')
        self.endYearInput = QSpinBox()
        self.endYearInput.setMinimum(2025)
        self.endYearInput.setMaximum(2036)

        self.startMonth = QLabel('Mês de inicio: ')
        self.startMonthInput = QComboBox()
        months = [calendar.month_name[i] for i in range(1,13)]
        self.startMonthInput.addItems(months)
        self.startMonthInput.currentTextChanged.connect(self.update_end_month) # REVISAR @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ViniciusCeles

        self.endMonth = QLabel('Mês de fim: ')
        self.endMonthInput = QComboBox()
        self.endMonthInput.addItems(months)

        self.moneyValue = QLabel('Valor: ')
        self.moneyValueInput = QDoubleSpinBox()
        self.moneyValueInput.setPrefix('R$ ')
        self.moneyValueInput.setDecimals(2)
        self.moneyValueInput.setMaximum(999999999.99)

        self.comments = QLabel('Observação: ')
        self.commentsInput = QLineEdit()
        self.commentsInput.setPlaceholderText('Digite sua observação')

        moneyForm = [
            (self.startYear, self.startYearInput),
            (self.endYear, self.endYearInput),
            (self.startMonth, self.startMonthInput),
            (self.endMonth, self.endMonthInput),
            (self.moneyValue, self.moneyValueInput),
            (self.comments, self.commentsInput)
        ]

        #adicionando inputs ao layout de inputs
        for row, (moneyTitle, moneyInput) in enumerate(moneyForm):
            moneyTitle.setFixedSize(100,30)
            moneyInput.setFixedSize(86,30)
            moneyTitle.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            self.formButtonsLayout.addWidget(moneyTitle, row, 0)
            self.formButtonsLayout.addWidget(moneyInput, row, 1)
        
        #adicionando layout deinputs ao mainlayout
        self.buttonsFrameLayout.addLayout(self.formButtonsLayout)

        #botões enviar e cancelar
        self.sendButton = QPushButton('Enviar')
        self.sendButton.setFixedSize(86,30)

        #função botao enviar e tecla enter
        self.sendButton.clicked.connect(self.sendMoney)
        self.enterPressed.connect(self.sendMoney)
        
        self.cancelButton = QPushButton('Cancelar')
        self.cancelButton.setFixedSize(86,30)

        #função botao cancelar (fecha a janela)
        self.cancelButton.clicked.connect(self.closeAddMoneyForm)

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
    def closeAddMoneyForm(self):
        self.reject()

    #funcao enviar (sendButton)
    def sendMoney(self): 
        data = self.getMoneyData()
        if data["start_year"] == "":
            start_year_error = QMessageBox(self.parent()) #type: ignore
            start_year_error.setWindowTitle('Erro no ano selecionado')
            start_year_error.setIcon(QMessageBox.Icon.Warning)
            start_year_error.setText('O ano selecionado não pode ser vazio')
            start_year_error.setStandardButtons(QMessageBox.StandardButton.Ok)
            error = start_year_error.exec()
            if error -- QMessageBox.StandardButton.Ok:
                start_year_error.close()
        elif data["end_year"] == "":
            end_year_error = QMessageBox(self.parent()) #type: ignore
            end_year_error.setWindowTitle('Erro no ano selecionado')
            end_year_error.setIcon(QMessageBox.Icon.Warning)
            end_year_error.setText('O ano selecionado não pode ser vazio')
            end_year_error.setStandardButtons(QMessageBox.StandardButton.Ok)
            error = end_year_error.exec()
            if error -- QMessageBox.StandardButton.Ok:
                end_year_error.close()
        elif data["money_value"] < 0:
            money_value_error = QMessageBox(self.parent()) #type: ignore
            money_value_error.setWindowTitle('Erro no valor da entrada')
            money_value_error.setIcon(QMessageBox.Icon.Warning)
            money_value_error.setText('O valor da entrada não pode ser menor que 0')
            money_value_error.setStandardButtons(QMessageBox.StandardButton.Ok)
            error = money_value_error.exec()
            if error -- QMessageBox.StandardButton.Ok:
                money_value_error.close()
        else:
            self.accept()

    def update_end_month(self):
        self.endMonthInput.clear()
        months = [calendar.month_name[i] for i in range(1,13)]
        start_index = self.startMonthInput.currentIndex()
        if self.startYearInput.value() == self.endYearInput.value():
            self.endMonthInput.clear()
            self.endMonthInput.addItems(months[start_index:])
        else:
            self.endMonthInput.addItems(months)

    def update_end_year(self):
        self.endYearInput.clear()
        self.endYearInput.setValue(self.startYearInput.value())
        self.endYearInput.setRange(self.startYearInput.value(), 2036)
        
        

    #(armazena informações)
    def getMoneyData(self):
        data = {
        "start_year": self.startYearInput.text().strip(),
        "end_year": self.endYearInput.text(),  
        "start_month": self.startMonthInput.currentText().strip(),
        "end_month": self.endMonthInput.currentText().strip(),
        "money_value": self.moneyValueInput.value(),
        "comments": self.commentsInput.text()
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