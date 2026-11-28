# Classe que representa um usuário do sistema
class Usuario:
    def __init__(self, nome, email, tipo):
        # Inicializa um usuário com nome, email e tipo ("locador" ou "locatario")
        self.nome = nome
        self.email = email
        self.tipo = tipo  # Define se o usuário é um locador ou locatário

    # Método que verifica se o email passado como argumento é igual ao do usuário
    def mesmo_email(self, outro_email):
        return self.email == outro_email

    # Método que verifica se o tipo passado como argumento é igual ao do usuário
    def mesmo_tipo(self, outro_tipo):
        return self.tipo == outro_tipo
