# === Importações ===
import tkinter as tk  # Biblioteca padrão para GUI em Python
from tkinter import messagebox, ttk  # Caixa de mensagens e tabela
from datetime import datetime  # Manipulação de datas
from filme import *  # Classe Filme
from PIL import Image, ImageTk  # Manipulação e exibição de imagens
from io import BytesIO  # Buffer para carregar imagens da internet
import requests  # Para requisições HTTP
import threading  # Para executar buscas em segundo plano (sem travar a interface)

# === Classe principal da interface ===
class JanelaPrincipal(tk.Tk):
    def __init__(self, sistema):
        super().__init__()
        self.sistema = sistema  # Referência ao controlador/sistema principal
        self.title("Pesquisa de Filmes")  # Título da janela
        self.geometry("800x600")  # Tamanho da janela
        self.modo_grade = False  # Flag para alternar visualização
        self.imagens_carregadas = []  # Guarda imagens para não serem destruídas
        self.pagina_atual = 1  # Página atual da navegação por resultados

        # === Filtros de pesquisa (nome, gênero, data) ===
        frame = tk.Frame(self)
        frame.pack(pady=10)

        tk.Label(frame, text="Nome:").grid(row=0, column=0)
        self.entry_nome = tk.Entry(frame)
        self.entry_nome.grid(row=0, column=1)

        tk.Label(frame, text="Gênero:").grid(row=1, column=0)
        self.entry_genero = tk.Entry(frame)
        self.entry_genero.grid(row=1, column=1)

        tk.Label(frame, text="Data de lançamento:").grid(row=2, column=0)
        self.entry_data = tk.Entry(frame)
        self.entry_data.grid(row=2, column=1)

        # === Botões principais ===
        botoes = tk.Frame(self)
        botoes.pack()
        tk.Button(botoes, text="Pesquisar", command=self.resetar_pagina).pack(side="left", padx=5)
        tk.Button(botoes, text="Alternar Visualização", command=self.alternar_visualizacao).pack(side="left", padx=5)

        # === Tabela (modo lista) ===
        self.tree = ttk.Treeview(self, columns=("nome", "genero", "data"), show="headings")
        self.tree.heading("nome", text="Nome")
        self.tree.heading("genero", text="Gênero")
        self.tree.heading("data", text="Data")
        self.tree.pack(expand=True, fill='both', padx=10)

        tk.Button(self, text="Adicionar Filme", command=self.adicionar_filme).pack(pady=5)

        # === Navegação por página ===
        navegacao = tk.Frame(self)
        navegacao.pack(pady=5)
        tk.Button(navegacao, text="Anterior", command=self.pagina_anterior).pack(side='left', padx=10)
        tk.Button(navegacao, text="Próxima", command=self.pagina_proxima).pack(side='left', padx=10)

        # === Canvas para visualização em grade (pôsteres) ===
        self.canvas_grade = tk.Canvas(self)
        self.scrollbar_y = tk.Scrollbar(self, orient='vertical', command=self.canvas_grade.yview)
        self.canvas_grade.configure(yscrollcommand=self.scrollbar_y.set)

        # Inicialmente oculto
        self.scrollbar_y.pack_forget()
        self.canvas_grade.pack_forget()

        # Container para imagens
        self.container_grade = tk.Frame(self.canvas_grade)
        self.canvas_grade.create_window((0, 0), window=self.container_grade, anchor='n')

        self.frame_grade = tk.Frame(self.container_grade)
        self.frame_grade.pack(anchor='n', pady=20)

        for col in range(3):  # 3 colunas de pôster
            self.frame_grade.grid_columnconfigure(col, weight=1)

        # Atualiza área de rolagem
        def configurar_scroll(event):
            self.canvas_grade.configure(scrollregion=self.canvas_grade.bbox("all"))
        self.container_grade.bind("<Configure>", configurar_scroll)

    # === Reseta para página 1 e pesquisa ===
    def resetar_pagina(self):
        self.pagina_atual = 1
        self.pesquisar()

    # === Avança página ===
    def pagina_proxima(self):
        self.pagina_atual += 1
        self.pesquisar()

    # === Volta página ===
    def pagina_anterior(self):
        if self.pagina_atual > 1:
            self.pagina_atual -= 1
            self.pesquisar()

    # === Realiza busca de filmes ===
    def pesquisar(self):
        nome = self.entry_nome.get()
        genero = self.entry_genero.get()
        data = self.entry_data.get()
        resultados = self.sistema.base.buscar_filmes(nome, genero, data, pagina=self.pagina_atual)

        # Limpa dados anteriores
        for row in self.tree.get_children():
            self.tree.delete(row)
        for widget in self.frame_grade.winfo_children():
            widget.destroy()
        self.imagens_carregadas.clear()

        if self.modo_grade:
            # Mostra modo grade com pôster
            self.tree.pack_forget()
            self.canvas_grade.pack(side='left', fill='both', expand=True)
            self.scrollbar_y.pack(side='right', fill='y')
            # Roda em thread para não travar
            threading.Thread(target=lambda: self.exibir_grade(resultados)).start()
        else:
            # Mostra modo lista/tabela
            self.canvas_grade.pack_forget()
            self.scrollbar_y.pack_forget()
            self.tree.pack(expand=True, fill='both')

            for filme in resultados:
                try:
                    if filme.nome and filme.genero and filme.data_lancamento:
                        self.tree.insert('', 'end', values=(filme.nome, filme.genero, filme.data_lancamento))
                except Exception as e:
                    print("Erro ao inserir na tabela:", e)

    # === Abre janela para adicionar novo filme ===
    def adicionar_filme(self):
        def salvar():
            nome = entry_nome.get()
            genero = entry_genero.get()
            data = entry_data.get()
            try:
                datetime.strptime(data, "%Y-%m-%d")  # Verifica formato da data
                filme = Filme(nome, genero, data)
                self.sistema.base.adicionar_filme(filme)
                messagebox.showinfo("Sucesso", "Filme adicionado.")
                popup.destroy()
            except ValueError:
                messagebox.showerror("Erro", "Data inválida. Use o formato YYYY-MM-DD.")

        popup = tk.Toplevel(self)
        popup.title("Novo Filme")

        tk.Label(popup, text="Nome:").grid(row=0, column=0)
        entry_nome = tk.Entry(popup)
        entry_nome.grid(row=0, column=1)

        tk.Label(popup, text="Gênero:").grid(row=1, column=0)
        entry_genero = tk.Entry(popup)
        entry_genero.grid(row=1, column=1)

        tk.Label(popup, text="Data (YYYY-MM-DD):").grid(row=2, column=0)
        entry_data = tk.Entry(popup)
        entry_data.grid(row=2, column=1)

        tk.Button(popup, text="Salvar", command=salvar).grid(row=3, columnspan=2, pady=5)

    # === Alterna entre visualização em lista ou grade ===
    def alternar_visualizacao(self):
        self.modo_grade = not self.modo_grade
        self.pesquisar()

    # === Exibe os pôsteres dos filmes (modo grade) ===
    def exibir_grade(self, filmes):
        colunas = 3
        for i, filme in enumerate(filmes):
            try:
                # Requisição para obter dados completos do filme
                dados = requests.get(f"http://www.omdbapi.com/?apikey={self.sistema.base.api_key}&t={filme.nome}").json()
                poster_url = dados.get("Poster")
                if poster_url and poster_url != "N/A":
                    # Baixa e redimensiona a imagem
                    img_data = requests.get(poster_url).content
                    imagem = Image.open(BytesIO(img_data)).resize((100, 150))
                    imagem_tk = ImageTk.PhotoImage(imagem)
                    self.imagens_carregadas.append(imagem_tk)

                    # Cria frame para imagem e título
                    frame = tk.Frame(self.frame_grade, padx=10, pady=10)
                    frame.grid(row=i // colunas, column=i % colunas, padx=20, pady=10, sticky="n")

                    tk.Label(frame, image=imagem_tk).pack()
                    tk.Label(frame, text=filme.nome, wraplength=100).pack()
            except Exception as e:
                print("Erro ao carregar pôster:", e)
