# Importa a função de conexão com o banco de dados
from database import conectar

# Classe responsável por gerar relatórios de consumo dos usuários
class Relatorio:
    @staticmethod
    def gerar(usuario_id, usuario_nome):
        # Estabelece conexão com o banco de dados
        conn = conectar()
        cursor = conn.cursor()

        # Consulta os alimentos consumidos por um usuário específico, ordenados por data
        cursor.execute("""
            SELECT c.dia, a.nome, a.calorias, a.quantidade, a.macronutriente
            FROM consumo c
            JOIN alimentos a ON c.alimento_id = a.id
            WHERE c.usuario_id = ?
            ORDER BY c.dia
        """, (usuario_id,))

        registros = cursor.fetchall()  # Obtém os resultados da consulta
        conn.close()                   # Fecha a conexão com o banco

        # Caso não haja nenhum consumo registrado
        if not registros:
            print(f"\nNenhum consumo registrado para {usuario_nome}.")
            return

        # Exibe o cabeçalho do relatório
        print(f"\nRelatório de consumo para {usuario_nome}:")
        dados_por_dia = {}

        # Organiza os registros por dia em um dicionário
        for dia, nome, calorias, quantidade, macro in registros:
            if dia not in dados_por_dia:
                dados_por_dia[dia] = []
            dados_por_dia[dia].append((nome, calorias, quantidade, macro))

        # Exibe os dados agrupados por dia com total calórico
        for dia, alimentos in dados_por_dia.items():
            total_kcal = sum(a[1] for a in alimentos)  # Soma das calorias do dia
            print(f"\n📅 Dia: {dia} - Total: {total_kcal:.2f} kcal")
            for nome, calorias, quantidade, macro in alimentos:
                print(f"   🍽️ {nome} | {quantidade}g | {calorias} kcal | Macro: {macro}")
