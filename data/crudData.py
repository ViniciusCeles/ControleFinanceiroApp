from typing import TypedDict
import sqlite3
import calendar

class SpentData(TypedDict):
    name: str
    value: float
    category: str
    date: str

class MoneyData(TypedDict):
    start_year: str
    end_year: str
    start_month: str
    end_month: str
    money_value: float
    comments: str

class Query():        
    def addSpent(self, db, data: SpentData):
        sql = (
            f'INSERT INTO {db.SPENT_TABLE_NAME} '
            '(nome, valor, data, categoria) '
            'VALUES '
            '(?,?,?,?)'
        )

        db.cursor.execute(sql, [data['name'], data['value'],  data['date'], data['category']])
        db.connection.commit()

    def addMoney(self, db, data: MoneyData):
        months = list(calendar.month_name)
        
        start_year = int(data['start_year'])
        end_year = int(data['end_year'])

        start_month = months.index(data['start_month'])
        end_month = months.index(data['end_month'])

        value = data['money_value']

        comments = data['comments']

        money_to_add = []

        current_year = start_year 
        current_month = start_month 

        while (current_year, current_month) <= (end_year, end_month):
            money_to_add.append((months[current_month], current_year, value, comments))

            current_month += 1
            if current_month > 12:
                current_month = 1
                current_year += 1

        sql = (
            f'INSERT INTO {db.MONEY_TABLE_NAME} (mes, ano, entradas, observacao) '
            'VALUES '
            '(?,?,?,?) '
            'ON CONFLICT '
            '(mes,ano) '
            'DO UPDATE SET '
            'entradas = excluded.entradas, observacao = excluded.observacao'
        )
        db.cursor.executemany(sql, money_to_add)
        db.connection.commit()

    def filterSpent(self, db, month:str, year:str):
        months = list(calendar.month_name)
        sql = f"""
            SELECT nome, categoria, FORMAT('R$ %.2f', valor), STRFTIME("%d/%m/%Y", data)
            FROM {db.SPENT_TABLE_NAME}
            WHERE 
                STRFTIME("%m", data) = ? 
                AND STRFTIME("%Y", data) = ?
            ORDER BY data ASC
            """
        
        db.cursor.execute(sql, [f'{months.index(month):02d}', year])
        return db.cursor.fetchall()