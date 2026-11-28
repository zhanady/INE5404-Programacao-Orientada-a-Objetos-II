# Importa a classe responsável por calcular o metabolismo basal
from models.metabolismo import CalculadoraMetabolismo

# Classe base que representa uma pessoa com dados básicos
class Pessoa:
    def __init__(self, nome, idade, peso, altura):
        # Atributos privados com underscore (convenção de encapsulamento)
        self._nome = nome
        self._idade = idade
        self._peso = peso
        self._altura = altura  # altura em metros

    # Métodos "getters" para acessar os atributos da pessoa
    def get_nome(self):
        return self._nome

    def get_idade(self):
        return self._idade

    def get_peso(self):
        return self._peso

    def get_altura(self):
        return self._altura

    # Método "setter" para atualizar o peso da pessoa
    def set_peso(self, novo_peso):
        self._peso = novo_peso

# Classe Usuario herda de Pessoa e adiciona informações específicas como objetivo e sexo
class Usuario(Pessoa):
    def __init__(self, nome, idade, peso, altura, objetivo, sexo="masculino"):
        super().__init__(nome, idade, peso, altura)  # Chama o construtor da classe base (Pessoa)
        self._objetivo = objetivo                    # Ex: emagrecer, ganhar massa, manter peso
        self._sexo = sexo                            # Padrão é "masculino", mas pode ser alterado

    # Método que calcula o metabolismo basal (TMB) do usuário
    def calcular_metabolismo_basal(self):
        altura_cm = self.get_altura() * 100  # Converte altura de metros para centímetros
        # Utiliza a CalculadoraMetabolismo para retornar o TMB
        return CalculadoraMetabolismo.calcular_tmb(
            self.get_peso(), altura_cm, self.get_idade(), self._sexo
        )
