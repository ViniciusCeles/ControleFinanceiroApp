import sys
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import QMainWindow, QApplication
from ui.ui_mainWindow.uiMainWindow import UiMainWindow
from colors.styles import dark_style
from qt_core import *
from data.database import DataBase
from ui.ui_dialogs.spentDialog import SpentForm
from ui.ui_dialogs.moneyDialog import MoneyForm
from data.crudData import Query


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.db = DataBase() #database
        self.query = Query() #objeto de consulta do mainwindow

        self.ui = UiMainWindow()
        self.ui.configMainWindow(self)

        #função expandir menu
        self.ui.expandMenuButton.clicked.connect(self.expandMenu)
        
        #função gastos
        self.ui.addSpentButton.clicked.connect(self.spentDialog)

        #função money
        self.ui.addMoneyButton.clicked.connect(self.moneyDialog)

        #função atualiza tabela
        self.ui.selected_year.currentTextChanged.connect(self.updateSpent)
        self.ui.selected_month.currentTextChanged.connect(self.updateSpent)

    #executa filtro, define numero de linha tabela, adiciona valores
    def updateSpent(self):
        result = self.query.filterSpent(
            self.db, 
            self.ui.selected_month.currentText(), 
            self.ui.selected_year.currentText()
        )
        self.ui.table.setRowCount(len(result))

        for row_num, row in enumerate(result): # para cada numero_linha (tupla de valores) e tupla de valores
            for column_num, value in enumerate(row): # para cada numero_valor e valor
                cell_value = QTableWidgetItem(str(value)) # definindo valor como Item da tabela (valor de celula)
                self.ui.table.setItem(row_num,column_num,cell_value) # adiciona valor na linha x e coluna y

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
            #self.ui.expandMenuButton.setStyleSheet(dark_style)

        self.leftMenuAnimation = QPropertyAnimation(self.ui.leftMenu, b"minimumWidth")
        self.leftMenuAnimation.setStartValue(self.ui.leftMenu.width())
        self.leftMenuAnimation.setEndValue(new_width)
        self.leftMenuAnimation.setDuration(500)
        self.leftMenuAnimation.setEasingCurve(QEasingCurve.Type.InOutSine)
        self.leftMenuAnimation.start()

    def spentDialog(self):
        self.spentForm = SpentForm(self)
        self.spentForm.setWindowTitle('Gastos')
        self.spentForm.exec()

    def moneyDialog(self):
        self.moneyForm = MoneyForm(self)
        self.moneyForm.setWindowTitle('Entradas')
        self.moneyForm.exec()

    def closeEvent(self, event: QCloseEvent):
        self.db.cursor.execute(f'DELETE FROM {self.db.SPENT_TABLE_NAME}')
        self.db.cursor.execute(f'DELETE FROM sqlite_sequence WHERE name="{self.db.SPENT_TABLE_NAME}"')
        self.db.cursor.execute(f'DELETE FROM {self.db.MONEY_TABLE_NAME}')
        self.db.cursor.execute(f'DELETE FROM sqlite_sequence WHERE name="{self.db.MONEY_TABLE_NAME}"')
        self.db.connection.commit()
        self.db.close_connection()
        event.accept()
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()