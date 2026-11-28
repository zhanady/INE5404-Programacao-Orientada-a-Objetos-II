import tkinter as tk                          # Interface gráfica (GUI)
from views.main_view import MainView          # A interface principal da aplicação
from models.categoria import Categoria        # Modelo da categoria de despesas
from models.despesa import Despesa            # Modelo da despesa
from datetime import datetime                 # Para manipulação de datas
from collections import defaultdict           # Dicionário com valor padrão automático

# Lista de categorias fixas usadas no sistema
CATEGORIAS_FIXAS = [
    "Educação", "Energia", "Água", "Internet",
    "Alimentação", "Transporte", "Residência", "Entretenimento"
]

class Controller:
    # Inicializa o controlador da aplicação
    def __init__(self):
        # Cria um dicionário com as categorias fixas, cada uma com limite 0.0
        self.categorias = {nome: Categoria(nome, 0.0) for nome in CATEGORIAS_FIXAS}

        self.root = tk.Tk()                # Cria a janela principal do tkinter
        self.view = MainView(self.root, self)  # Cria a interface passando a janela e o controlador

    # Adiciona uma nova despesa em uma categoria
    def adicionar_despesa(self, valor, categoria, data, descricao):
        if categoria not in self.categorias:
            return  # Ignora se a categoria não existir
        despesa = Despesa(valor, categoria, data, descricao)  # Cria uma nova despesa
        self.categorias[categoria].adicionar_despesa(despesa)  # Adiciona à lista da categoria

    # Gera o relatório em PDF para um mês e ano específicos
    def gerar_relatorio_mes(self, mes, ano):
        from reports.pdf_generator import gerar_pdf_mes  # Importa a função geradora de PDF
        gerar_pdf_mes(self.categorias, mes, ano)         # Chama a função passando as categorias

    # Retorna a lista de nomes das categorias
    def get_categorias(self):
        return list(self.categorias.keys())

    # Retorna os meses (e anos) em que há despesas registradas
    def get_meses_disponiveis(self):
        meses = set()  # Usado para evitar duplicações
        for cat in self.categorias.values():
            for desp in cat.despesas:
                try:
                    data = datetime.strptime(desp.data, "%d/%m/%Y")
                    meses.add((data.month, data.year))  # Adiciona a tupla (mês, ano)
                except:
                    pass  # Ignora erros de formatação de data
        return sorted(meses)  # Ordena cronologicamente

    # Retorna uma análise comparativa de gastos por categoria ao longo do tempo
    def get_analise_comparativa(self):
        dados = defaultdict(lambda: defaultdict(float))  # dados["mm/aaaa"][categoria] = total
        for categoria in self.categorias.values():
            for despesa in categoria.despesas:
                try:
                    data = datetime.strptime(despesa.data, "%d/%m/%Y")
                    chave = f"{data.month:02d}/{data.year}"  # Exemplo: "03/2024"
                    dados[chave][categoria.nome] += despesa.valor
                except:
                    continue
        return dict(sorted(dados.items()))  # Retorna os dados ordenados por data

    # Gera alertas se houver aumento de mais de 50% em alguma categoria em relação ao mês anterior
    def get_alertas_de_aumento(self):
        analise = self.get_analise_comparativa()
        alertas = []
        chaves = list(analise.keys())  # Lista de meses disponíveis

        for i in range(1, len(chaves)):  # Compara o mês atual com o anterior
            atual = analise[chaves[i]]
            anterior = analise[chaves[i - 1]]

            for cat in atual:
                if cat in anterior:
                    anterior_val = anterior[cat]
                    atual_val = atual[cat]
                    # Verifica se houve aumento superior a 50%
                    if anterior_val > 0 and (atual_val - anterior_val) / anterior_val > 0.5:
                        alertas.append(
                            f"Aumento em '{cat}' de {chaves[i - 1]} para {chaves[i]}: R$ {anterior_val:.2f} → R$ {atual_val:.2f}"
                        )
        return alertas

    # Inicia o loop principal da interface
    def run(self):
        # Atualiza a tela com os alertas de aumento de gastos
        self.view.atualizar_alertas(self.get_alertas_de_aumento())
        self.root.mainloop()  # Inicia o loop do tkinter (abre a janela e mantém ativa)
