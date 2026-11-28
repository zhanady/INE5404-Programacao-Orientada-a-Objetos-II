# ==========================
# IMPORTAÇÕES
# ==========================
import json  # Para ler e escrever dados em arquivos JSON
import os    # Para verificar se o arquivo existe no sistema

# ==========================
# CLASSE Usuario
# Representa um usuário individual com nome e senha
# ==========================
class Usuario:
    def __init__(self, nome, senha):
        # Validação: a senha não pode conter o nome do usuário (ignorando maiúsculas/minúsculas)
        if nome.lower() in senha.lower():
            raise ValueError("A senha não pode conter o nome do usuário.")
        self.nome = nome  # Armazena o nome do usuário
        self.senha = senha  # Armazena a senha

    def to_dict(self):
        # Converte o objeto para um dicionário, útil para salvar em JSON
        return {"nome": self.nome, "senha": self.senha}

# ==========================
# CLASSE UsuarioManager
# Responsável por gerenciar os usuários: carregar, salvar, autenticar, cadastrar
# ==========================
class UsuarioManager:
    def __init__(self, arquivo="usuarios.json"):
        self.arquivo = arquivo  # Nome do arquivo onde os usuários são salvos
        self.usuarios = self.carregar()  # Lista de usuários carregados do arquivo

    def carregar(self):
        # Se o arquivo de usuários existe:
        if os.path.exists(self.arquivo):
            with open(self.arquivo, 'r', encoding='utf-8') as f:
                dados = json.load(f)  # Lê os dados JSON e converte para lista de dicionários
                # Converte cada dicionário em um objeto Usuario
                return [Usuario(**u) for u in dados]
        return []  # Caso o arquivo não exista, retorna lista vazia

    def salvar(self):
        # Salva a lista de usuários no arquivo JSON
        with open(self.arquivo, 'w', encoding='utf-8') as f:
            json.dump([u.to_dict() for u in self.usuarios], f, indent=4)

    def cadastrar(self, nome, senha):
        # Verifica se já existe um usuário com o mesmo nome
        if any(u.nome == nome for u in self.usuarios):
            raise ValueError("Usuário já existe.")
        # Cria novo usuário e adiciona à lista
        novo = Usuario(nome, senha)
        self.usuarios.append(novo)
        self.salvar()  # Salva a nova lista com o novo usuário incluído

    def autenticar(self, nome, senha):
        # Verifica se existe um usuário com nome e senha correspondentes
        return any(u.nome == nome and u.senha == senha for u in self.usuarios)
