class Categoria:
    # Construtor da classe: define o nome da categoria e um limite opcional de gastos
    def __init__(self, nome, limite=0.0):
        self.nome = nome                  # Nome da categoria (ex: "Alimentação", "Transporte")
        self.limite = limite              # Limite de gastos (padrão: 0.0, ou seja, sem limite)
        self.despesas = []                # Lista para armazenar objetos do tipo Despesa

    # Método para adicionar uma nova despesa à categoria
    def adicionar_despesa(self, despesa):
        self.despesas.append(despesa)     # Insere o objeto despesa na lista

    # Método para calcular o total gasto na categoria
    def total_gasto(self):
        return sum(d.valor for d in self.despesas)  # Soma todos os valores das despesas

    # Método que verifica se o total gasto ultrapassa o limite definido
    def excedeu_limite(self):
        return self.total_gasto() > self.limite  # Retorna True se passou do limite, False caso contrário
