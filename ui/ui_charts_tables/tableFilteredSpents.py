from qt_core import *

class FilteredTable(QTableWidget):
    def __init__(self, rows=0, columns=4, parent=None):
        super().__init__(rows, columns, parent)


        #Cabeçalhos
        self.setHorizontalHeaderLabels(['Nome', 'Categoria', 'Valor', 'Data'])
        
        #Coluna tamanho fixo
        self.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.verticalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )