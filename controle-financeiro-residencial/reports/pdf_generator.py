from fpdf import FPDF                  # Biblioteca para gerar PDFs
from datetime import datetime          # Usada para manipular datas

def gerar_pdf_mes(categorias, mes, ano):
    pdf = FPDF()                       # Cria um novo objeto PDF
    pdf.add_page()                     # Adiciona uma página ao PDF
    pdf.set_font("Arial", "B", 16)     # Define a fonte como Arial, negrito, tamanho 16
    pdf.set_text_color(40, 40, 40)     # Define a cor do texto (um cinza escuro)

    # Formata o nome do mês por extenso com a primeira letra maiúscula
    nome_mes = datetime(ano, mes, 1).strftime("%B").capitalize()

    # Título centralizado do relatório
    pdf.cell(200, 10, txt=f"Relatório de Despesas - {nome_mes}/{ano}", ln=True, align="C")
    pdf.ln(10)  # Pula uma linha

    totais_mes = {}  # Dicionário para armazenar os totais por categoria

    # Itera sobre as categorias
    for nome, categoria in categorias.items():
        despesas_mes = []

        # Filtra as despesas do mês e ano informados
        for d in categoria.despesas:
            try:
                data_desp = datetime.strptime(d.data, "%d/%m/%Y")  # Converte string para data
                if data_desp.month == mes and data_desp.year == ano:
                    despesas_mes.append(d)
            except:
                continue  # Ignora erros de conversão de data

        if not despesas_mes:
            continue  # Se não houver despesas na categoria nesse mês, pula

        # Cabeçalho da categoria
        pdf.set_font("Arial", "B", 14)
        pdf.set_fill_color(230, 230, 250)  # Cor de fundo lilás claro
        pdf.set_text_color(0)              # Texto preto
        pdf.cell(0, 10, f"Categoria: {nome}", ln=True, fill=True)
        pdf.set_font("Arial", size=12)

        total = 0  # Total da categoria no mês

        # Lista cada despesa
        for despesa in despesas_mes:
            linha = f"  {despesa.data} | R${despesa.valor:.2f} | {despesa.descricao}"
            pdf.cell(0, 10, txt=linha, ln=True)
            total += despesa.valor

        totais_mes[nome] = total  # Guarda o total da categoria

        # Exibe o total da categoria
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, f"  Total: R${total:.2f}", ln=True)

        # Verifica se o limite da categoria foi ultrapassado
        if categoria.limite > 0 and total > categoria.limite:
            pdf.set_text_color(200, 0, 0)  # Texto vermelho
            pdf.cell(0, 10, "  ** LIMITE EXCEDIDO **", ln=True)
            pdf.set_text_color(0)  # Volta ao preto

        pdf.ln(5)  # Espaço entre categorias

    # --- Análise de aumento de gastos em relação ao mês anterior ---
    from collections import defaultdict

    historico = defaultdict(lambda: defaultdict(float))  # Armazena os totais por categoria por mês/ano

    # Preenche o histórico com todas as despesas
    for nome, categoria in categorias.items():
        for desp in categoria.despesas:
            try:
                data = datetime.strptime(desp.data, "%d/%m/%Y")
                chave = f"{data.month:02d}/{data.year}"  # Ex: "03/2024"
                historico[chave][categoria.nome] += desp.valor
            except:
                continue

    # Cria nova página para o relatório de aumentos
    pdf.add_page()
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Análise de Aumento de Gastos", ln=True)
    pdf.ln(5)

    alertas = []  # Lista de alertas de aumento

    # Ordena as chaves cronologicamente
    chaves = sorted(historico.keys(), key=lambda x: (int(x.split("/")[1]), int(x.split("/")[0])))

    # Compara mês atual com o anterior
    for i in range(1, len(chaves)):
        atual = historico[chaves[i]]
        anterior = historico[chaves[i - 1]]

        if chaves[i] != f"{mes:02d}/{ano}":
            continue  # Ignora se não for o mês analisado

        for cat in atual:
            if cat in anterior:
                anterior_val = anterior[cat]
                atual_val = atual[cat]
                # Se o aumento for maior que 50%, cria um alerta
                if anterior_val > 0 and (atual_val - anterior_val) / anterior_val > 0.5:
                    alertas.append(
                        f"Aumento em '{cat}' de {chaves[i - 1]} para {chaves[i]}: R$ {anterior_val:.2f} -> R$ {atual_val:.2f}"
                    )

    # Escreve os alertas no PDF
    pdf.set_font("Arial", size=12)
    if alertas:
        for alerta in alertas:
            pdf.cell(0, 10, txt="ALERTA: " + alerta, ln=True)
    else:
        pdf.cell(0, 10, txt="Nenhum aumento significativo detectado neste mês.", ln=True)

    # Gera e salva o PDF com nome baseado no mês e ano
    nome_arquivo = f"relatorio_{nome_mes}_{ano}.pdf"
    pdf.output(nome_arquivo)
