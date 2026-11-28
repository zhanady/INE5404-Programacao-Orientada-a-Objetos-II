
# Classe principal que gerencia a base de filmes e inicia a janela principal do sistema
class SistemaFilmes:
    def __init__(self, api_key):
        # Importa localmente a classe BaseDeFilmes para evitar importações circulares
        from basedefilme import BaseDeFilmes
        self.base = BaseDeFilmes(api_key)  # Cria a base de dados (com API e arquivo JSON)

    # Método para abrir a janela principal do sistema (interface do usuário)
    def abrir_principal(self):
        # Importa localmente JanelaPrincipal para evitar importação circular
        from janelaprincipal import JanelaPrincipal
        app = JanelaPrincipal(self)  # Cria a janela passando o próprio sistema
        app.mainloop()  # Inicia o loop da interface gráfica
