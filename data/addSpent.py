from typing import TypedDict
import sqlite3

class Data(TypedDict):
    name: str
    value: float
    category: str
    date: str

class Query():        
    def addSpent(self, db, data: Data):
        sql = (
            f'INSERT INTO {db.SPENT_TABLE_NAME} '
            '(nome, valor, data, categoria) '
            'VALUES '
            '(?,?,?,?)'
        )

        db.cursor.execute(sql, [data['name'], data['value'],  data['date'], data['category']])
        db.connection.commit()