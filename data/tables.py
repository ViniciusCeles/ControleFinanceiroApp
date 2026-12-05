import sqlite3
from pathlib import Path

class DataBase():
    def __init__(self):
        self.DB_PATH = Path(__file__).parent / 'Money_Spent_database.sqlite3'
        self.SPENT_TABLE_NAME = 'spents'
        self.MONEY_TABLE_NAME = 'money'

        self.set_connection()
        self.create_tables()
        self.cursor.execute(
            f'INSERT INTO {self.SPENT_TABLE_NAME} (id, nome, valor, data, categoria) '
            'VALUES '
            '(NULL, "TESTE1", 100, "2024/01/01", "a"),' 
            '(NULL, "TESTE2", 100, "2024/01/02", "a"),'
            '(NULL, "TESTE3", 100, "2024/01/03", "a"),' 
            '(NULL, "TESTE4", 100, "2024/01/04", "a"),' 
            '(NULL, "TESTE5", 200, "2025/01/01", "a"),' 
            '(NULL, "TESTE6", 200, "2025/01/02", "a"),' 
            '(NULL, "TESTE7", 200, "2025/01/03", "a"),' 
            '(NULL, "TESTE8", 200, "2025/01/04", "a"),' 
            '(NULL, "TESTE9", 300, "2026/01/01", "a"),' 
            '(NULL, "TESTE10", 300, "2026/01/02", "a"),' 
            '(NULL, "TESTE11", 300, "2026/01/03", "a"),' 
            '(NULL, "TESTE12", 300, "2026/01/04", "a"),' 
            '(NULL, "TESTE13", 400, "2026/02/01", "a"),' 
            '(NULL, "TESTE14", 400, "2026/02/01", "a"),' 
            '(NULL, "TESTE15", 500, "2026/03/01", "a"),' 
            '(NULL, "TESTE16", 500, "2026/03/01", "a")' 
        )
        self.connection.commit()

    def set_connection(self):
        self.connection = sqlite3.connect(self.DB_PATH)
        self.cursor = self.connection.cursor()

    def create_tables(self):
        self.create_spend_table()
        self.create_money_table()
        self.connection.commit()

    def create_spend_table(self):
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
            'ano TEXT NOT NULL,'
            'entradas REAL NOT NULL,'
            'observacao TEXT,'
            'UNIQUE(mes,ano)'
            ')'
        )

    def close_connection(self):
        self.connection.close()