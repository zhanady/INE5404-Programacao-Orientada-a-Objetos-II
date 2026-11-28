# Importa o Tkinter para interface gráfica
import tkinter as tk
from tkinter import messagebox, ttk

# Importa funções do banco de dados
from database import criar_tabelas, inserir_usuario, buscar_usuarios, inserir_alimento, inserir_consumo, conectar

# Importa classes de domínio e serviços
from models.pessoa import Usuario
from services.relatorio import Relatorio
from models.metabolismo import CalculadoraMetabolismo

# Cria as tabelas no banco de dados (caso ainda não existam)
criar_tabelas()

# Classe principal da aplicação gráfica
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Controle de Dieta")        # Título da janela
        self.geometry("600x500")               # Tamanho da janela

        self.tabs = ttk.Notebook(self)         # Criação das abas
        self.tabs.pack(expand=True, fill="both")

        # Inicialização das abas
        self.criar_tela_usuario()
        self.criar_tela_alimento()
        self.criar_tela_consumo()
        self.criar_tela_relatorio()
        self.criar_tela_utilitarios()

    # Aba para cadastrar usuários
    def criar_tela_usuario(self):
        frame = ttk.Frame(self.tabs)
        self.tabs.add(frame, text="Cadastro de Usuário")

        # Campos de entrada para dados do usuário
        tk.Label(frame, text="Nome").grid(row=0, column=0)
        tk.Label(frame, text="Idade").grid(row=1, column=0)
        tk.Label(frame, text="Peso (kg)").grid(row=2, column=0)
        tk.Label(frame, text="Altura (m)").grid(row=3, column=0)
        tk.Label(frame, text="Objetivo").grid(row=4, column=0)

        self.nome_u = tk.Entry(frame)
        self.idade_u = tk.Entry(frame)
        self.peso_u = tk.Entry(frame)
        self.altura_u = tk.Entry(frame)
        self.objetivo_u = tk.Entry(frame)

        # Posiciona os campos na interface
        self.nome_u.grid(row=0, column=1)
        self.idade_u.grid(row=1, column=1)
        self.peso_u.grid(row=2, column=1)
        self.altura_u.grid(row=3, column=1)
        self.objetivo_u.grid(row=4, column=1)

        # Botão para cadastrar o usuário
        tk.Button(frame, text="Cadastrar", command=self.cadastrar_usuario).grid(row=5, column=0, columnspan=2, pady=10)

    # Aba para cadastrar alimentos
    def criar_tela_alimento(self):
        frame = ttk.Frame(self.tabs)
        self.tabs.add(frame, text="Cadastro de Alimento")

        tk.Label(frame, text="Nome").grid(row=0, column=0)
        tk.Label(frame, text="Quantidade (g)").grid(row=1, column=0)
        tk.Label(frame, text="Calorias").grid(row=2, column=0)
        tk.Label(frame, text="Macronutriente").grid(row=3, column=0)

        self.nome_a = tk.Entry(frame)
        self.qtd_a = tk.Entry(frame)
        self.cal_a = tk.Entry(frame)
        self.macro_a = tk.Entry(frame)

        self.nome_a.grid(row=0, column=1)
        self.qtd_a.grid(row=1, column=1)
        self.cal_a.grid(row=2, column=1)
        self.macro_a.grid(row=3, column=1)

        # Botão para cadastrar alimento
        tk.Button(frame, text="Cadastrar", command=self.cadastrar_alimento).grid(row=4, column=0, columnspan=2, pady=10)

    # Aba para registrar consumo de alimentos
    def criar_tela_consumo(self):
        frame = ttk.Frame(self.tabs)
        self.tabs.add(frame, text="Registro de Consumo")

        # Campos para inserir dados do consumo
        tk.Label(frame, text="ID Usuário").grid(row=0, column=0)
        tk.Label(frame, text="Dia (YYYY-MM-DD)").grid(row=1, column=0)
        tk.Label(frame, text="Nome do Alimento").grid(row=2, column=0)
        tk.Label(frame, text="Quantidade").grid(row=3, column=0)
        tk.Label(frame, text="Calorias").grid(row=4, column=0)
        tk.Label(frame, text="Macronutriente").grid(row=5, column=0)

        self.id_u_c = tk.Entry(frame)
        self.dia_c = tk.Entry(frame)
        self.nome_c = tk.Entry(frame)
        self.qtd_c = tk.Entry(frame)
        self.cal_c = tk.Entry(frame)
        self.macro_c = tk.Entry(frame)

        self.id_u_c.grid(row=0, column=1)
        self.dia_c.grid(row=1, column=1)
        self.nome_c.grid(row=2, column=1)
        self.qtd_c.grid(row=3, column=1)
        self.cal_c.grid(row=4, column=1)
        self.macro_c.grid(row=5, column=1)

        # Botão para registrar consumo
        tk.Button(frame, text="Registrar Consumo", command=self.registrar_consumo).grid(row=6, column=0, columnspan=2, pady=10)

    # Aba para gerar relatório de consumo
    def criar_tela_relatorio(self):
        frame = ttk.Frame(self.tabs)
        self.tabs.add(frame, text="Relatório")

        tk.Label(frame, text="ID Usuário").grid(row=0, column=0)
        self.id_u_r = tk.Entry(frame)
        self.id_u_r.grid(row=0, column=1)

        # Botão para gerar relatório
        tk.Button(frame, text="Gerar Relatório", command=self.gerar_relatorio).grid(row=1, column=0, columnspan=2, pady=10)

        # Área de texto para exibir relatório
        self.text_relatorio = tk.Text(frame, height=15, width=70)
        self.text_relatorio.grid(row=2, column=0, columnspan=2)

    # Aba com utilitários diversos
    def criar_tela_utilitarios(self):
        frame = ttk.Frame(self.tabs)
        self.tabs.add(frame, text="Utilitários")

        # Cálculo do metabolismo basal (TMB)
        tk.Label(frame, text="ID do Usuário para TMB").grid(row=0, column=0)
        self.id_tmb = tk.Entry(frame)
        self.id_tmb.grid(row=0, column=1)
        tk.Button(frame, text="Calcular TMB", command=self.calcular_tmb).grid(row=1, column=0, columnspan=2, pady=5)

        # Exportação de relatório
        tk.Label(frame, text="ID do Usuário para Exportar Relatório").grid(row=2, column=0)
        self.id_export = tk.Entry(frame)
        self.id_export.grid(row=2, column=1)
        tk.Button(frame, text="Exportar Relatório", command=self.exportar_relatorio).grid(row=3, column=0, columnspan=2, pady=5)

        # Listar usuários cadastrados
        tk.Button(frame, text="Listar Usuários", command=self.listar_usuarios).grid(row=4, column=0, columnspan=2, pady=5)
        self.lista_usuarios = tk.Text(frame, height=6, width=50)
        self.lista_usuarios.grid(row=5, column=0, columnspan=2, pady=5)

        # Botão para apagar todos os dados do banco
        tk.Button(frame, text="⚠️ Apagar TODOS os dados", command=self.apagar_dados, bg="red", fg="white").grid(row=6, column=0, columnspan=2, pady=10)

    # Função para cadastrar usuário no banco
    def cadastrar_usuario(self):
        try:
            nome = self.nome_u.get()
            idade = int(self.idade_u.get())
            peso = float(self.peso_u.get())
            altura = float(self.altura_u.get())
            objetivo = self.objetivo_u.get()
            inserir_usuario(nome, idade, peso, altura, objetivo)
            messagebox.showinfo("Sucesso", f"Usuário {nome} cadastrado!")
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    # Função para cadastrar alimento no banco
    def cadastrar_alimento(self):
        try:
            nome = self.nome_a.get()
            qtd = float(self.qtd_a.get())
            cal = float(self.cal_a.get())
            macro = self.macro_a.get()
            inserir_alimento(nome, qtd, cal, macro)
            messagebox.showinfo("Sucesso", f"Alimento {nome} cadastrado!")
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    # Função para registrar consumo alimentar de um usuário
    def registrar_consumo(self):
        try:
            id_usuario = int(self.id_u_c.get())
            dia = self.dia_c.get()
            nome = self.nome_c.get()
            qtd = float(self.qtd_c.get())
            cal = float(self.cal_c.get())
            macro = self.macro_c.get()

            conn = conectar()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO alimentos (nome, quantidade, calorias, macronutriente) VALUES (?, ?, ?, ?)",
                (nome, qtd, cal, macro)
            )
            alimento_id = cursor.lastrowid
            conn.commit()
            conn.close()

            inserir_consumo(id_usuario, alimento_id, dia)
            messagebox.showinfo("Sucesso", "Consumo registrado!")
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    # Gera relatório de consumo de um usuário
    def gerar_relatorio(self):
        try:
            id_usuario = int(self.id_u_r.get())
            usuarios = buscar_usuarios()
            nome_usuario = next((u[1] for u in usuarios if u[0] == id_usuario), None)
            if not nome_usuario:
                messagebox.showwarning("Aviso", "Usuário não encontrado.")
                return

            conn = conectar()
            cursor = conn.cursor()
            cursor.execute("""SELECT c.dia, a.nome, a.calorias, a.quantidade, a.macronutriente
                              FROM consumo c
                              JOIN alimentos a ON c.alimento_id = a.id
                              WHERE c.usuario_id = ?
                              ORDER BY c.dia""", (id_usuario,))
            registros = cursor.fetchall()
            conn.close()

            self.text_relatorio.delete(1.0, tk.END)

            if not registros:
                self.text_relatorio.insert(tk.END, "Nenhum consumo registrado.")
                return

            self.text_relatorio.insert(tk.END, f"Relatório de consumo para {nome_usuario}:\n")
            dados_por_dia = {}
            for dia, nome, cal, qtd, macro in registros:
                if dia not in dados_por_dia:
                    dados_por_dia[dia] = []
                dados_por_dia[dia].append((nome, cal, qtd, macro))

            for dia, alimentos in dados_por_dia.items():
                total = sum(a[1] for a in alimentos)
                self.text_relatorio.insert(tk.END, f"\n📅 Dia: {dia} - Total: {total:.2f} kcal\n")
                for nome, cal, qtd, macro in alimentos:
                    self.text_relatorio.insert(tk.END, f"   🍽️ {nome} | {qtd}g | {cal} kcal | Macro: {macro}\n")
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    # Calcula o metabolismo basal de um usuário
    def calcular_tmb(self):
        try:
            usuarios = buscar_usuarios()
            id_usuario = int(self.id_tmb.get())
            for u in usuarios:
                if u[0] == id_usuario:
                    altura_cm = float(u[4]) * 100
                    tmb = CalculadoraMetabolismo.calcular_tmb(u[3], altura_cm, u[2], "masculino")
                    messagebox.showinfo("TMB", f"TMB de {u[1]}: {tmb:.2f} kcal/dia")
                    return
            messagebox.showwarning("Não encontrado", "Usuário não encontrado.")
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    # Exporta o relatório para um arquivo .txt
    def exportar_relatorio(self):
        try:
            id_usuario = int(self.id_export.get())
            usuarios = buscar_usuarios()
            nome_usuario = next((u[1] for u in usuarios if u[0] == id_usuario), None)
            if not nome_usuario:
                messagebox.showwarning("Aviso", "Usuário não encontrado.")
                return

            conn = conectar()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT c.dia, a.nome, a.calorias, a.quantidade, a.macronutriente
                FROM consumo c
                JOIN alimentos a ON c.alimento_id = a.id
                WHERE c.usuario_id = ?
                ORDER BY c.dia
            """, (id_usuario,))
            registros = cursor.fetchall()
            conn.close()

            if not registros:
                messagebox.showinfo("Relatório", "Nenhum registro encontrado.")
                return

            with open(f"relatorio_{nome_usuario}.txt", "w") as f:
                f.write(f"Relatório de consumo para {nome_usuario}:\n")
                dados_por_dia = {}
                for dia, nome, cal, qtd, macro in registros:
                    if dia not in dados_por_dia:
                        dados_por_dia[dia] = []
                    dados_por_dia[dia].append((nome, cal, qtd, macro))
                for dia, alimentos in dados_por_dia.items():
                    total = sum(a[1] for a in alimentos)
                    f.write(f"\nDia {dia} - Total: {total:.2f} kcal\n")
                    for nome, cal, qtd, macro in alimentos:
                        f.write(f"  {nome} | {qtd}g | {cal} kcal | {macro}\n")
            messagebox.showinfo("Sucesso", f"Relatório exportado como relatorio_{nome_usuario}.txt")
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    # Lista todos os usuários cadastrados
    def listar_usuarios(self):
        usuarios = buscar_usuarios()
        self.lista_usuarios.delete(1.0, tk.END)
        for u in usuarios:
            self.lista_usuarios.insert(tk.END, f"ID: {u[0]} | Nome: {u[1]}\n")

    # Remove todos os dados do banco (com confirmação)
    def apagar_dados(self):
        if messagebox.askyesno("Confirmação", "Tem certeza que deseja apagar TODOS os dados?"):
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM consumo")
            cursor.execute("DELETE FROM alimentos")
            cursor.execute("DELETE FROM usuarios")
            conn.commit()
            conn.close()
            messagebox.showinfo("Apagado", "Todos os dados foram removidos!")

# Execução da aplicação
if __name__ == "__main__":
    app = App()
    app.mainloop()
