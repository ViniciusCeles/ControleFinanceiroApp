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
            f"""INSERT INTO {self.SPENT_TABLE_NAME} (nome, valor, data, categoria) 
            VALUES
                ('Supermercado Bairro', 245.80, '2026-12-02', 'Alimentação'),
                ('Conta de Luz', 168.40, '2026-12-05', 'Moradia'),
                ('Internet Fibra', 119.90, '2026-12-07', 'Moradia'),
                ('Passagem de Ônibus', 52.00, '2026-12-09', 'Transporte'),
                ('Farmácia Central', 64.50, '2026-12-11', 'Saúde'),
                ('Almoço Restaurante', 42.00, '2026-12-13', 'Alimentação'),
                ('Assinatura Streaming', 39.90, '2026-12-15', 'Lazer'),
                ('Padaria da Esquina', 23.75, '2026-12-17', 'Alimentação'),
                ('Cinema', 56.00, '2026-12-19', 'Lazer'),
                ('Aplicativo de Corrida', 31.60, '2026-12-21', 'Transporte')"""
            )

        for registro in self.cursor.fetchall():
            print(registro)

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