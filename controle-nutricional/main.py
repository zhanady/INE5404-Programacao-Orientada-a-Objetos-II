# Importações dos módulos e classes necessárias
from models.pessoa import Usuario                      # Classe que representa um usuário (pessoa)
from models.alimento import Alimento                   # Classe que representa um alimento
from database import (                                 # Funções para manipular o banco de dados
    criar_tabelas,
    inserir_usuario,
    buscar_usuarios,
    inserir_alimento,
    inserir_consumo,
    conectar
)
from services.relatorio import Relatorio               # Classe para gerar relatórios nutricionais

# Cria as tabelas do banco de dados, se não existirem
criar_tabelas()

# Função para selecionar um usuário existente no banco
def selecionar_usuario():
    usuarios_data = buscar_usuarios()
    if not usuarios_data:
        print("Nenhum usuário encontrado.")
        return None

    print("\nUsuários disponíveis:")
    for u in usuarios_data:
        print(f"{u[0]}. {u[1]}")

    try:
        escolha = int(input("Escolha o ID do usuário: "))
    except ValueError:
        print("Entrada inválida.")
        return None

    for u in usuarios_data:
        if u[0] == escolha:
            # Cria uma instância de Usuario com os dados encontrados
            return Usuario(u[1], u[2], u[3], u[4], u[5])
    print("Usuário não encontrado.")
    return None

# Função para listar os alimentos cadastrados no banco
def listar_alimentos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, calorias, quantidade, macronutriente FROM alimentos")
    alimentos = cursor.fetchall()
    conn.close()

    if not alimentos:
        print("Nenhum alimento cadastrado.")
    else:
        print("\nAlimentos cadastrados:")
        for a in alimentos:
            print(f"{a[0]}. {a[1]} | {a[3]}g | {a[2]} kcal | {a[4]}")

# Programa principal
if __name__ == "__main__":
    while True:
        print("\n--- MENU DIETA ---")
        atividade = input(
            "Escolha entre: Cadastro de usuario, cadastro de alimento, listar alimentos, "
            "Registro de consumo diario, calculo de metabolismo basal, pegar relatorio ou sair \n"
        ).lower()

        if atividade == "sair":
            print("Encerrando o programa.")
            break

        # Cadastro de novo usuário
        elif atividade in ["cadastro de usuario", "usuario"]:
            nome = input("Nome: ")
            idade = int(input("Idade: "))
            peso = float(input("Peso (kg): "))
            altura = float(input("Altura (m): "))
            objetivo = input("Objetivo: ")
            sexo = input("Sexo (masculino/feminino): ")

            inserir_usuario(nome, idade, peso, altura, objetivo)
            print(f"Usuário {nome} cadastrado no banco de dados!")

        # Cadastro de novo alimento
        elif atividade in ["cadastro de alimento", "alimento"]:
            nome = input("Nome do alimento: ")
            quantidade = float(input("Quantidade em gramas: "))
            calorias = float(input("Calorias: "))
            macro = input("Macronutriente principal: ")

            inserir_alimento(nome, quantidade, calorias, macro)
            print(f"Alimento {nome} cadastrado no banco de dados.")

        # Listar alimentos já cadastrados
        elif atividade == "listar alimentos":
            listar_alimentos()

        # Registrar consumo de alimento por um usuário
        elif atividade == "registro de consumo diario":
            usuario_data = buscar_usuarios()
            if not usuario_data:
                print("Nenhum usuário encontrado.")
                continue

            print("Usuários:")
            for u in usuario_data:
                print(f"{u[0]}. {u[1]}")

            try:
                id_usuario = int(input("Escolha o ID do usuário: "))
            except ValueError:
                print("ID inválido.")
                continue

            dia = input("Dia do consumo (YYYY-MM-DD): ")
            nome = input("Nome do alimento: ")
            quantidade = float(input("Quantidade (g): "))
            calorias = float(input("Calorias: "))
            macro = input("Macronutriente principal: ")

            # Inserindo alimento na tabela alimentos
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO alimentos (nome, quantidade, calorias, macronutriente) VALUES (?, ?, ?, ?)",
                (nome, quantidade, calorias, macro)
            )
            alimento_id = cursor.lastrowid  # Pega o ID do alimento recém-inserido
            conn.commit()
            conn.close()

            # Associa o alimento ao usuário na tabela consumo
            inserir_consumo(id_usuario, alimento_id, dia)
            print("Registro de consumo salvo com sucesso.")

        # Calcular o metabolismo basal do usuário
        elif atividade in ["calculo de metabolismo basal", "metabolismo"]:
            usuario = selecionar_usuario()
            if usuario:
                metabolismo = usuario.calcular_metabolismo_basal()
                print(f"{usuario.get_nome()} - Metabolismo basal: {metabolismo:.2f} kcal/dia")

        # Gerar relatório nutricional do usuário
        elif atividade in ["pegar relatorio", "relatorio"]:
            usuarios_data = buscar_usuarios()
            if not usuarios_data:
                print("Nenhum usuário encontrado.")
                continue

            print("Usuários:")
            for u in usuarios_data:
                print(f"{u[0]}. {u[1]}")

            try:
                id_usuario = int(input("Escolha o ID do usuário: "))
            except ValueError:
                print("ID inválido.")
                continue

            nome_usuario = None
            for u in usuarios_data:
                if u[0] == id_usuario:
                    nome_usuario = u[1]
                    break

            if nome_usuario:
                Relatorio.gerar(id_usuario, nome_usuario)
            else:
                print("Usuário não encontrado.")

        else:
            print("Atividade não reconhecida. Tente novamente.")
