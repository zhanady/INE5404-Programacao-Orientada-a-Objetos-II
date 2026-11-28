# ======================
# IMPORTAÇÕES
# ======================
import tkinter as tk
from tkinter import messagebox
from usuario import UsuarioManager  # Importa o gerenciador de usuários para login e cadastro

# ======================
# JANELA DE LOGIN (Janela principal do sistema)
# ======================
class JanelaLogin(tk.Tk):
    def __init__(self):
        super().__init__()  # Inicializa a janela principal do Tkinter
        self.title("Login")  # Define o título da janela
        self.geometry("300x200")  # Define o tamanho da janela
        self.manager = UsuarioManager()  # Instância do gerenciador de usuários

        # Campo para nome de usuário
        tk.Label(self, text="Usuário:").pack()
        self.entry_usuario = tk.Entry(self)
        self.entry_usuario.pack()

        # Campo para senha (com ocultação)
        tk.Label(self, text="Senha:").pack()
        self.entry_senha = tk.Entry(self, show="*")
        self.entry_senha.pack()

        # Botão para realizar login
        tk.Button(self, text="Entrar", command=self.login).pack(pady=5)

        # Botão para abrir a tela de cadastro
        tk.Button(self, text="Cadastrar", command=self.abrir_cadastro).pack()

    # ======================
    # FUNÇÃO DE LOGIN
    # ======================
    def login(self):
        nome = self.entry_usuario.get()  # Recupera o nome digitado
        senha = self.entry_senha.get()  # Recupera a senha digitada
        if self.manager.autenticar(nome, senha):  # Tenta autenticar com o gerenciador
            self.destroy()  # Fecha a janela de login
            from sistemadefilmes import SistemaFilmes  # Importa o sistema de filmes (importação local para evitar erro circular)
            import os
            sistema = SistemaFilmes(os.environ.get("OMDB_API_KEY", ""))  # Chave da API OMDb lida da variavel de ambiente
            sistema.abrir_principal()  # Abre a janela principal
        else:
            messagebox.showerror("Erro", "Usuário ou senha inválidos.")  # Exibe erro se falhar

    # ======================
    # ABRE A JANELA DE CADASTRO
    # ======================
    def abrir_cadastro(self):
        JanelaCadastro(self.manager)  # Cria a janela de cadastro passando o gerenciador

# ======================
# JANELA DE CADASTRO DE USUÁRIOS
# ======================
class JanelaCadastro(tk.Toplevel):  # Janela secundária (não bloqueia o programa)
    def __init__(self, manager):
        super().__init__()  # Inicializa a janela Toplevel
        self.title("Cadastro")  # Título da janela
        self.manager = manager  # Gerenciador de usuários compartilhado

        # Campo para novo nome de usuário
        tk.Label(self, text="Novo usuário:").pack()
        self.entry_usuario = tk.Entry(self)
        self.entry_usuario.pack()

        # Campo para nova senha
        tk.Label(self, text="Senha:").pack()
        self.entry_senha = tk.Entry(self, show="*")
        self.entry_senha.pack()

        # Botão para realizar o cadastro
        tk.Button(self, text="Cadastrar", command=self.cadastrar).pack(pady=5)

    # ======================
    # FUNÇÃO DE CADASTRO
    # ======================
    def cadastrar(self):
        nome = self.entry_usuario.get()
        senha = self.entry_senha.get()
        try:
            self.manager.cadastrar(nome, senha)  # Tenta cadastrar com o gerenciador
            messagebox.showinfo("Sucesso", "Usuário cadastrado!")  # Mensagem de sucesso
            self.destroy()  # Fecha a janela após cadastro
        except ValueError as e:
            messagebox.showerror("Erro", str(e))  # Exibe mensagem de erro se houver problema
