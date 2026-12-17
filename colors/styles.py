DARK_BACKGROUND = '#251433'
DARK_WIDGETS = '#332042'
DARK_MAIN_COLOR = '#633CB0'
DARK_TEXT_C0L0R = '#FAF2FF'
DARK_HOVER = '#34196B'
DARK_PRESSED = '#A787E6'
DARK_CHART_COLOR1 = '#622CB0'
DARK_CHART_COLOR2 = "#B02C4D"
DARK_CHART_COLOR3 = "#2855B8"
DARK_CHART_COLOR4 = "#10A774"
DARK_CHART_COLOR5 = "#D1661F"


dark_style = f"""
#leftMenu {{
    background-color: {DARK_MAIN_COLOR};
}}

#leftMenu LeftPushButton {{
    background-color: {DARK_MAIN_COLOR};
    color: {DARK_TEXT_C0L0R};
    border: none;
    padding-left: 90px;
    font-family: Ebrima;
    font-size: 15px;
    text-align: left;
}}

#leftMenu LeftPushButton:hover {{
    background-color: {DARK_HOVER};
}}

#leftMenu LeftPushButton:pressed {{
    background-color: {DARK_PRESSED};
    
}}

#leftMenu LeftPushButton[active="true"] {{
    background-color: {DARK_PRESSED};   
    font-weight: bold;
}}

#leftMenu LeftPushButton[active="true"]:hover {{
    background-color: {DARK_HOVER};   
    font-weight: bold;
}}

#leftMenu LeftPushButton[active="false"] {{
    background-color: {DARK_MAIN_COLOR};   
    font-weight: normal;
}}

#leftMenu LeftPushButton[active="false"]:hover {{
    background-color: {DARK_HOVER};   
    font-weight: normal;
}}

#topBar {{
    background-color: {DARK_WIDGETS};
}}

#card #titlesum {{
    background-color: {DARK_MAIN_COLOR};
    color: {DARK_TEXT_C0L0R};
    font-size: 18px;
    font-family: Agenor Neue;
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
}}  

#card #valuesum {{
    background-color: {DARK_WIDGETS};
    color: {DARK_TEXT_C0L0R};
    font-size: 18px;
    font-family: Agenor Neue;
    border: none
}}

#card QComboBox#valuesum QAbstractItemView {{
    background-color: {DARK_WIDGETS};
    color: {DARK_TEXT_C0L0R};
    font-size: 18px;
    font-family: Agenor Neue;
}}

#content {{
    background-color: {DARK_BACKGROUND};
}}

#graph1 {{
    background-color: {DARK_WIDGETS};
    border-radius: 17px;
}}

#graph2 {{
    background-color: {DARK_WIDGETS};
    border-radius: 17px;
}}

#table {{
    background-color: {DARK_WIDGETS};
    border-radius: 17px;
}}

SpentForm #spentFormTitle {{
    font-family: Ebrima;
    font-size: 20px;
    font-weight: bold;
    padding-left: 14px;
    color: {DARK_TEXT_C0L0R};
    background-color: {DARK_WIDGETS}
}}

SpentForm #buttonsSpentFrame {{
    background-color: {DARK_BACKGROUND};
}}

SpentForm #spentFormTitle QLabel{{
    font-family: Ebrima;
    font-size: 20px;
    font-weight: bold;
    color: {DARK_TEXT_C0L0R};
}}

SpentForm QPushButton {{
    background-color: {DARK_MAIN_COLOR};
    color: {DARK_TEXT_C0L0R};
    font-family: Source Sans 3;
    font-size: 13px;
    border: none;
}}

SpentForm QPushButton:hover {{
    background-color: {DARK_HOVER};
}}

SpentForm QPushButton:pressed {{
    background-color: {DARK_PRESSED};
}}

AddSpentForm QFrame#buttonsAddSpentFrame {{
    background-color: {DARK_BACKGROUND};
}}

AddSpentForm #addSpentTitleBar {{
    font-family: Ebrima;
    font-size: 20px;
    font-weight: bold;
    padding-left: 14px;
    color: {DARK_TEXT_C0L0R};
    background-color: {DARK_WIDGETS}
}}

AddSpentForm QLabel {{
    background-color: {DARK_MAIN_COLOR};
    color: {DARK_TEXT_C0L0R};
    font-family: Source Sans 3;
    font-size: 13px;
    padding-left: 14px;
    border: none;
}}

AddSpentForm QPushButton {{
    background-color: {DARK_MAIN_COLOR};
    color: {DARK_TEXT_C0L0R};
    border: none;
}}

AddSpentForm QPushButton:hover {{
    background-color: {DARK_HOVER};

AddSpentForm QPushButton:pressed {{
    background-color: {DARK_PRESSED};
}}
}}

MoneyForm #moneyFormTitle {{
    font-family: Ebrima;
    font-size: 20px;
    font-weight: bold;
    padding-left: 14px;
    color: {DARK_TEXT_C0L0R};
    background-color: {DARK_WIDGETS}
}}

MoneyForm #buttonsMoneyFrame {{
    background-color: {DARK_BACKGROUND};
}}

MoneyForm #moneyFormTitle QLabel{{
    font-family: Ebrima;
    font-size: 20px;
    font-weight: bold;
    color: {DARK_TEXT_C0L0R};
}}

MoneyForm QPushButton {{
    background-color: {DARK_MAIN_COLOR};
    color: {DARK_TEXT_C0L0R};
    font-family: Source Sans 3;
    font-size: 13px;
    border: none;
}}

MoneyForm QPushButton:hover {{
    background-color: {DARK_HOVER};
}}

MoneyForm QPushButton:pressed {{
    background-color: {DARK_PRESSED};
}}

AddMoneyForm QFrame#buttonsAddMoneyFrame {{
    background-color: {DARK_BACKGROUND};
}}

AddMoneyForm #addMoneyTitleBar {{
    font-family: Ebrima;
    font-size: 20px;
    font-weight: bold;
    padding-left: 14px;
    color: {DARK_TEXT_C0L0R};
    background-color: {DARK_WIDGETS}
}}

AddMoneyForm QLabel {{
    background-color: {DARK_MAIN_COLOR};
    color: {DARK_TEXT_C0L0R};
    font-family: Source Sans 3;
    font-size: 13px;
    padding-left: 7px;
    border: none;
}}

AddMoneyForm QPushButton {{
    background-color: {DARK_MAIN_COLOR};
    color: {DARK_TEXT_C0L0R};
    border: none;
}}

AddMoneyForm QPushButton:hover {{
    background-color: {DARK_HOVER};

AddMoneyForm QPushButton:pressed {{
    background-color: {DARK_PRESSED};
}}
}}
"""