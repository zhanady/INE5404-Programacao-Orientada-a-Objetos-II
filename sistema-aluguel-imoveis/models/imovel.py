# Classe que representa um imóvel cadastrado no sistema
class Imovel:
    def __init__(self, locador_email, titulo, descricao, endereco, valor_diaria, disponivel_inicio, disponivel_fim):
        self.locador = locador_email        # E-mail do locador que cadastrou o imóvel
        self.titulo = titulo                # Título do anúncio (ex: "Apartamento na praia")
        self.descricao = descricao          # Descrição do imóvel
        self.endereco = endereco            # Endereço (pode incluir cidade e bairro)
        self.valor_diaria = valor_diaria
        self.disponivel_inicio = disponivel_inicio  # Data início da disponibilidade
        self.disponivel_fim = disponivel_fim        # Data fim da disponibilidade    # Valor da diária em reais

    # Verifica se o imóvel atende aos filtros de busca
    def combina_com_filtro(self, local, preco_min, preco_max):
        return (
            local.lower() in self.endereco.lower()                       # Verifica se o local aparece no endereço
            and (not preco_min or self.valor_diaria >= preco_min)       # Verifica se o valor está acima do mínimo
            and (not preco_max or self.valor_diaria <= preco_max)       # Verifica se o valor está abaixo do máximo
        )
