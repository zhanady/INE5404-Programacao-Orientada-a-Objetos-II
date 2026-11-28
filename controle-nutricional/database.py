# Importa o módulo sqlite3 para trabalhar com banco de dados SQLite
import sqlite3

# Função para criar uma conexão com o banco de dados 'nutricao.db'
def conectar():
    return sqlite3.connect("nutricao.db")

# Função responsável por criar as tabelas necessárias no banco de dados
def criar_tabelas():
    conn = conectar()            # Estabelece conexão com o banco
    cursor = conn.cursor()       # Cria um cursor para executar comandos SQL

    # Criação da tabela 'usuarios' com os dados pessoais e objetivo nutricional
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        idade INTEGER,
        peso REAL,
        altura REAL,
        objetivo TEXT
    )
    """)

    # Criação da tabela 'alimentos' com dados nutricionais dos alimentos
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alimentos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        quantidade REAL,
        calorias REAL,
        macronutriente TEXT
    )
    """)

    # Criação da tabela 'consumo' para registrar o que cada usuário consumiu em determinado dia
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS consumo (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario_id INTEGER,
        alimento_id INTEGER,
        dia TEXT,
        FOREIGN KEY(usuario_id) REFERENCES usuarios(id),
        FOREIGN KEY(alimento_id) REFERENCES alimentos(id)
    )
    """)

    conn.commit()     # Salva as alterações no banco
    conn.close()      # Fecha a conexão

# Função para inserir um novo usuário na tabela 'usuarios'
def inserir_usuario(nome, idade, peso, altura, objetivo):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usuarios (nome, idade, peso, altura, objetivo) VALUES (?, ?, ?, ?, ?)",
                   (nome, idade, peso, altura, objetivo))
    conn.commit()
    conn.close()

# Função para buscar todos os usuários cadastrados no banco
def buscar_usuarios():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")  # Busca todos os registros da tabela 'usuarios'
    usuarios = cursor.fetchall()              # Recupera todos os resultados da consulta
    conn.close()
    return usuarios                           # Retorna a lista de usuários

# Função para inserir um novo alimento na tabela 'alimentos'
def inserir_alimento(nome, quantidade, calorias, macronutriente):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO alimentos (nome, quantidade, calorias, macronutriente) VALUES (?, ?, ?, ?)",
                   (nome, quantidade, calorias, macronutriente))
    conn.commit()
    conn.close()

# Função para registrar um consumo (alimento consumido por um usuário em um dia específico)
def inserir_consumo(usuario_id, alimento_id, dia):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO consumo (usuario_id, alimento_id, dia) VALUES (?, ?, ?)",
                   (usuario_id, alimento_id, dia))
    conn.commit()
    conn.close()
