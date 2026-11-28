class Despesa:
    # Construtor da classe Despesa
    def __init__(self, valor, categoria, data, descricao):
        self.valor = valor            # Valor da despesa (float ou int, ex: 50.00)
        self.categoria = categoria    # Nome da categoria (string, ex: "Transporte")
        self.data = data              # Data da despesa (string no formato "dd/mm/aaaa", ex: "15/03/2024")
        self.descricao = descricao    # Descrição da despesa (ex: "Uber para o trabalho")
