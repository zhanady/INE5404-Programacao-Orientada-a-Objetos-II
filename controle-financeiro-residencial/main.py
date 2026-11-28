# Importa a classe Controller do módulo controller dentro do pacote controllers
from controllers.controller import Controller

# Verifica se o script está sendo executado diretamente (e não importado como módulo)
if __name__ == "__main__":
    # Cria uma instância da classe Controller
    app = Controller()
    
    # Inicia a aplicação chamando o método run da instância Controller
    app.run()
