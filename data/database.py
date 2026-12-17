import sqlite3
from pathlib import Path

class DataBase():
    def __init__(self):
        self.DB_PATH = Path(__file__).parent / 'Money_Spent_database.sqlite3'
        self.SPENT_TABLE_NAME = 'spents'
        self.MONEY_TABLE_NAME = 'money'

        self.set_connection()
        self.create_tables()

        self.connection.commit()

    def set_connection(self):
        self.connection = sqlite3.connect(self.DB_PATH)
        self.cursor = self.connection.cursor()

    def create_tables(self):
        self.create_spent_table()
        self.create_money_table()
        self.connection.commit()

    def create_spent_table(self):
        self.cursor.execute(
            f'CREATE TABLE IF NOT EXISTS {self.SPENT_TABLE_NAME}'
            '('
            'id INTEGER PRIMARY KEY AUTOINCREMENT,'
            'nome TEXT NOT NULL,'
            'valor REAL NOT NULL,'
            'data TEXT NOT NULL,'
            'categoria TEXT NOT NULL'
            ')'
        )

    def create_money_table(self):
        self.cursor.execute(
            f'CREATE TABLE IF NOT EXISTS {self.MONEY_TABLE_NAME}'
            '('
            'id INTEGER PRIMARY KEY AUTOINCREMENT,'
            'mes TEXT NOT NULL,'
            'ano INTEGER NOT NULL,'
            'entradas REAL NOT NULL,'
            'observacao TEXT,'
            'UNIQUE(mes,ano)'
            ')'
        )

    def close_connection(self):
        self.connection.close()