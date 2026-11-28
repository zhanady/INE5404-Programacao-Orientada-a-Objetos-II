# Importa a biblioteca tkinter para construção de interfaces gráficas
import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime  # Importa datetime para manipulação de datas

# Define a classe da interface principal da aplicação
class MainView:
    def __init__(self, root, controller):
        self.controller = controller  # Referência ao controlador (MVC)

        self.root = root  # Janela principal
        self.controller = controller
        self.root.title("Controle Financeiro Residencial")  # Define o título da janela

        # Label para exibir notificações (oculta por padrão)
        self.notification_label = tk.Label(root, text="", fg="white", bg="red", font=("Arial", 10), anchor="w")
        self.notification_label.pack_forget()

        # Cria abas (tabs) com o widget Notebook
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(padx=10, pady=10, expand=True, fill='both')

        # Cria os frames (abas) do sistema
        self.frame_despesas = tk.Frame(self.notebook)
        self.frame_limites = tk.Frame(self.notebook)
        self.frame_relatorios = tk.Frame(self.notebook)
        self.frame_alertas = tk.Frame(self.notebook)

        # Adiciona cada aba ao notebook
        self.notebook.add(self.frame_despesas, text="Registrar Despesas")
        self.notebook.add(self.frame_limites, text="Definir Limites")
        self.notebook.add(self.frame_relatorios, text="Gerar Relatórios")
        self.notebook.add(self.frame_alertas, text="Alertas de Aumento")

        # Inicializa o conteúdo de cada aba
        self.init_despesas_tab()
        self.init_limites_tab()
        self.init_relatorios_tab()
        self.init_alertas_tab()

        # Label para alerta lateral (inicialmente escondido)
        self.lateral_notification = tk.Label(root, text="", fg="white", bg="darkred", font=("Arial", 10))
        self.lateral_notification.place_forget()

    # Inicializa a aba de registro de despesas
    def init_despesas_tab(self):
        tk.Label(self.frame_despesas, text="Valor:").grid(row=0, column=0)
        self.valor_entry = tk.Entry(self.frame_despesas)
        self.valor_entry.grid(row=0, column=1)

        tk.Label(self.frame_despesas, text="Categoria:").grid(row=1, column=0)
        self.categoria_var = tk.StringVar(self.frame_despesas)
        categorias = self.controller.get_categorias()  # Busca categorias disponíveis
        self.categoria_var.set(categorias[0])
        self.categoria_menu = tk.OptionMenu(self.frame_despesas, self.categoria_var, *categorias)
        self.categoria_menu.grid(row=1, column=1)

        tk.Label(self.frame_despesas, text="Data (DD/MM/AAAA):").grid(row=2, column=0)
        self.data_entry = tk.Entry(self.frame_despesas)
        self.data_entry.grid(row=2, column=1)

        tk.Label(self.frame_despesas, text="Descrição:").grid(row=3, column=0)
        self.descricao_entry = tk.Entry(self.frame_despesas)
        self.descricao_entry.grid(row=3, column=1)

        # Botão para adicionar despesa
        tk.Button(self.frame_despesas, text="Adicionar Despesa", command=self.adicionar_despesa).grid(row=4, column=0, columnspan=2, pady=10)

    # Inicializa a aba de definição de limites por categoria
    def init_limites_tab(self):
        row = 0
        self.limite_entries = {}
        for categoria in self.controller.get_categorias():
            tk.Label(self.frame_limites, text=f"{categoria}:").grid(row=row, column=0)
            entry = tk.Entry(self.frame_limites)
            entry.grid(row=row, column=1)
            self.limite_entries[categoria] = entry
            row += 1
        # Botão para salvar os limites definidos
        tk.Button(self.frame_limites, text="Salvar Limites", command=self.salvar_limites).grid(row=row, column=0, columnspan=2, pady=10)

    # Inicializa a aba de geração de relatórios
    def init_relatorios_tab(self):
        tk.Label(self.frame_relatorios, text="Selecionar Mês/Ano:").pack(pady=10)
        self.mes_ano_var = tk.StringVar(self.frame_relatorios)
        self.mes_ano_dropdown = tk.OptionMenu(self.frame_relatorios, self.mes_ano_var, "")
        self.mes_ano_dropdown.pack(pady=5)
        tk.Button(self.frame_relatorios, text="Gerar Relatório", command=self.gerar_relatorio).pack(pady=10)
        self.atualizar_opcoes_meses()

    # Inicializa a aba de alertas
    def init_alertas_tab(self):
        self.alertas_text = tk.Text(self.frame_alertas, wrap="word", height=20, width=60, state="disabled")
        self.alertas_text.pack(padx=10, pady=10)

    # Atualiza os alertas exibidos na aba correspondente
    def atualizar_alertas(self, alertas):
        self.alertas_text.configure(state="normal")
        self.alertas_text.delete("1.0", tk.END)
        if alertas:
            for alerta in alertas:
                self.alertas_text.insert(tk.END, f"⚠️ {alerta}")
        else:
            self.alertas_text.insert(tk.END, "Nenhum aumento significativo detectado.")
        self.alertas_text.configure(state="disabled")

    # Atualiza as opções do menu de meses disponíveis para geração de relatório
    def atualizar_opcoes_meses(self):
        meses = self.controller.get_meses_disponiveis()
        if meses:
            opcoes = [f"{m:02d}/{a}" for m, a in meses]
            self.mes_ano_var.set(opcoes[0])
            menu = self.mes_ano_dropdown["menu"]
            menu.delete(0, "end")
            for opcao in opcoes:
                menu.add_command(label=opcao, command=lambda v=opcao: self.mes_ano_var.set(v))
        else:
            self.mes_ano_var.set("")
            menu = self.mes_ano_dropdown["menu"]
            menu.delete(0, "end")

    # Gera relatório para o mês/ano selecionado
    def gerar_relatorio(self):
        valor = self.mes_ano_var.get()
        if not valor:
            messagebox.showwarning("Aviso", "Nenhum mês disponível.")
            return
        mes, ano = map(int, valor.split("/"))
        self.controller.gerar_relatorio_mes(mes, ano)
        messagebox.showinfo("Relatório Gerado", f"Relatório de {valor} foi gerado com sucesso!")

    # Adiciona uma nova despesa com validações e atualizações visuais
    def adicionar_despesa(self):
        try:
            valor = float(self.valor_entry.get())
            categoria = self.categoria_var.get()
            data = self.data_entry.get()
            descricao = self.descricao_entry.get()
            data_dt = datetime.strptime(data, "%d/%m/%Y")
            mes = data_dt.month
            ano = data_dt.year
            self.controller.adicionar_despesa(valor, categoria, data, descricao)

            # Verifica se limite foi excedido
            cat = self.controller.categorias[categoria]
            total_mes = sum(
                d.valor for d in cat.despesas
                if datetime.strptime(d.data, "%d/%m/%Y").month == mes and
                   datetime.strptime(d.data, "%d/%m/%Y").year == ano
            )

            if valor > cat.limite or total_mes > cat.limite:
                msg = f"Atenção! Limite excedido na categoria: {categoria} ({mes:02d}/{ano})"
                self.notification_label.config(text=msg)
                self.notification_label.pack(fill="x")
                self.lateral_notification.config(text="⚠️ " + msg)
                self.lateral_notification.place(relx=1.0, rely=0.0, anchor="ne")
                messagebox.showwarning("Limite Excedido", msg)
            else:
                self.notification_label.pack_forget()
                self.lateral_notification.place_forget()

            self.atualizar_opcoes_meses()
            self.atualizar_alertas(self.controller.get_alertas_de_aumento())
            messagebox.showinfo("Sucesso", "Despesa adicionada com sucesso!")
        except ValueError:
            messagebox.showerror("Erro", "Valor inválido!")

    # Salva os limites de cada categoria
    def salvar_limites(self):
        for categoria, entry in self.limite_entries.items():
            try:
                limite = float(entry.get())
                self.controller.categorias[categoria].limite = limite
            except ValueError:
                pass  # Ignora valores inválidos
        messagebox.showinfo("Limites Atualizados", "Limites de gastos foram atualizados com sucesso.")
