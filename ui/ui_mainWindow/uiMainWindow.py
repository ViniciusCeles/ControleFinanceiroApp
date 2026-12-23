from qt_core import *
from ui.ui_buttons.leftMenuPushbutton import LeftPushButton
from colors.styles import dark_style
from pathlib import Path
import calendar
from ui.ui_charts_tables.tableFilteredSpents import FilteredTable

class UiMainWindow():
    def configMainWindow(self, parent: QMainWindow):
        parent.setMinimumSize(1280,720)
        parent.setWindowTitle("Controle de Gastos")

        self.centralWidget = QFrame()

        self.mainLayout = QHBoxLayout(self.centralWidget)
        self.mainLayout.setContentsMargins(0,0,0,0)
        self.mainLayout.setSpacing(0)

        self.leftMenu = QFrame()
        self.leftMenu.setObjectName("leftMenu")
        self.leftMenu.setMinimumHeight(720)
        self.leftMenu.setMinimumWidth(90)
        self.leftMenu.setMaximumWidth(90)

        self.leftMenuLayout = QVBoxLayout(self.leftMenu)
        self.leftMenuLayout.setContentsMargins(0,0,0,20)
        self.leftMenuLayout.setSpacing(0)

        self.expandMenuButton = LeftPushButton('Ocultar Menu', icon_file='Extend_Menu.svg')
        self.addSpentButton = LeftPushButton('Gastos', icon_file='Spend.svg')
        self.addMoneyButton = LeftPushButton('Ganhos', icon_file='Money.svg', icon_width=26)

        self.leftMenuLayout.addWidget(self.expandMenuButton)
        self.leftMenuLayout.addWidget(self.addSpentButton)
        self.leftMenuLayout.addWidget(self.addMoneyButton)
        self.leftMenuLayout.addStretch()

        self.settingsButton = LeftPushButton('Configurações', icon_file='Settings.svg')
        self.leftMenuLayout.addWidget(self.settingsButton)

        self.content = QFrame()
        self.content.setObjectName("content")

        self.contentLayout = QVBoxLayout(self.content)
        self.contentLayout.setContentsMargins(0,0,0,0)
        self.contentLayout.setSpacing(14)

        self.topBar = QFrame()
        self.topBar.setObjectName('topBar')
        self.topBar.setMinimumHeight(38)
        self.topBar.setContentsMargins(0,0,0,0)

        self.topBarLayout = QHBoxLayout(self.topBar)
        self.topBarLayout.setContentsMargins(0,0,0,0)
        self.topBarLayout.setSpacing(0)

        self.titleText = QLabel('RESUMO FINANCEIRO')
        self.titleText.setStyleSheet(
            'padding-left:15px;' \
            'font-size: 20px;'
            'font-family: Ebrima;'
            'font-weight: bold;' 
            'color: #FAF2FF;'
            )

        self.topBarLayout.addWidget(self.titleText)
        
        self.contentLayout.addWidget(self.topBar, alignment=Qt.AlignmentFlag.AlignTop)

        self.summaryLayout = QHBoxLayout()
        self.summaryLayout.setContentsMargins(0,0,0,0)
        self.summaryLayout.setSpacing(15)
        self.summaryLayout.addStretch()

        summary = {
            'Mes' : 'mes',
            'Ano' : 'ano',
            'Entrada' : 'R$ xxxx,xx',
            'Saída' : 'R$ xxxx,xx',
            'Saldo' : 'R$ xxxx,xx',
        }

        for summary_title, summary_value in summary.items():
            title = QLabel(summary_title)
            title.setObjectName('titlesum')
            title.setFixedSize(127,25)
            title.setAlignment(Qt.AlignmentFlag.AlignCenter)

            if summary_value == "mes":
                months = [calendar.month_name[i] for i in range(1,13)]
                value = QComboBox()
                value.setObjectName('valuesum')
                value.setFixedSize(127,25)
                value.addItems(months)
                value.setEditable(True) # torna o campo editavel (fiz isso par alinhar)
                value.lineEdit().setAlignment(Qt.AlignmentFlag.AlignCenter)
                value.lineEdit().setReadOnly(True) 
                self.selected_month = value
            elif summary_value == 'ano':
                years = [str(i) for i in range(2025,2036)]
                value = QComboBox()
                value.setObjectName('valuesum')
                value.setFixedSize(127,25)
                value.addItems(years)
                value.setEditable(True)
                value.lineEdit().setAlignment(Qt.AlignmentFlag.AlignCenter)
                value.lineEdit().setReadOnly(True)
                self.selected_year = value
            else:
                value = QLabel(summary_value)
                value.setObjectName('valuesum')
                value.setFixedSize(127,25)
                value.setAlignment(Qt.AlignmentFlag.AlignCenter)


            card = QFrame()
            card.setObjectName('card')

            cardLayout = QVBoxLayout(card)
            cardLayout.setContentsMargins(0,0,0,0)
            cardLayout.setSpacing(0)
            cardLayout.addWidget(title)
            cardLayout.addWidget(value)
            self.summaryLayout.addWidget(card)

        self.summaryLayout.addStretch()
        self.contentLayout.addLayout(self.summaryLayout)

        self.graphsFrame = QFrame()
        self.graphsFrame.setObjectName('graphs')
        self.graphsFrame.setContentsMargins(20,0,20,24)

        self.graphsFrameLayout = QHBoxLayout(self.graphsFrame)
        self.graphsFrameLayout.setContentsMargins(0,0,0,0)
        self.graphsFrameLayout.setSpacing(15)

        self.chartsColumnLayout = QVBoxLayout()
        self.chartsColumnLayout.setContentsMargins(0,0,0,0)
        self.chartsColumnLayout.setSpacing(15)

        self.chartFrame1 = QFrame()
        self.chartFrame1.setMinimumWidth(436)
        self.chartFrame1.setMaximumWidth(555)
        self.chartFrame1.setObjectName('graph1')
        
        self.chartFrame2 = QFrame()
        self.chartFrame2.setMinimumWidth(436)
        self.chartFrame2.setMaximumWidth(555)
        self.chartFrame2.setObjectName('graph2')

        self.chartsColumnLayout.addWidget(self.chartFrame1)
        self.chartsColumnLayout.setContentsMargins(0,0,0,0)
        self.chartsColumnLayout.addWidget(self.chartFrame2)

        self.tableFrame = QFrame()
        self.tableFrame.setObjectName('table')
        
        self.tableFrameLayout = QVBoxLayout(self.tableFrame)
        self.table = FilteredTable()
        self.tableFrameLayout.addWidget(self.table)

        self.tableColumnLayout = QVBoxLayout()
        self.tableColumnLayout.setContentsMargins(11,11,11,11)
        self.tableColumnLayout.addWidget(self.tableFrame)

        self.graphsFrameLayout.addLayout(self.chartsColumnLayout)#,stretch=555)
        self.graphsFrameLayout.addLayout(self.tableColumnLayout)#,stretch=574)

        self.contentLayout.addWidget(self.graphsFrame, stretch=1)
        # self.contentLayout.addStretch() # essencial para jogar os cards em baixo da titleBar

        self.mainLayout.addWidget(self.leftMenu)
        self.mainLayout.addWidget(self.content)

        self.setStyle()
        parent.setCentralWidget(self.centralWidget)

    def setStyle(self):
        self.centralWidget.setStyleSheet(dark_style)