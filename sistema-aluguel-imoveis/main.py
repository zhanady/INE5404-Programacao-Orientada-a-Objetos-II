# Importações necessárias
import tkinter as tk
from tkinter import ttk, messagebox
from controller import Controller  # Importa o controlador com a lógica do sistema

# Classe principal da aplicação gráfica
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Aluguel de Imóveis")
        self.geometry("900x600")
        self.controller = Controller()  # Instancia o controlador do sistema
        self.usuario_logado = None  # Armazena o usuário logado no momento
        self.tela_login()  # Inicia com a tela de login

    # Tela de login e cadastro
    def tela_login(self):
        for widget in self.winfo_children():
            widget.destroy()  # Limpa todos os elementos da janela

        # Frame com campos de login
        frame = tk.Frame(self)
        frame.pack(pady=50)

        tk.Label(frame, text="Email:").grid(row=0, column=0)
        self.email_entry = tk.Entry(frame)
        self.email_entry.grid(row=0, column=1)

        tk.Label(frame, text="Nome:").grid(row=1, column=0)
        self.nome_entry = tk.Entry(frame)
        self.nome_entry.grid(row=1, column=1)

        tk.Label(frame, text="Tipo:").grid(row=2, column=0)
        self.tipo_var = tk.StringVar(value="locatario")
        # Combobox para escolher entre locador e locatário
        ttk.Combobox(frame, textvariable=self.tipo_var, values=["locador", "locatario"]).grid(row=2, column=1)

        tk.Button(frame, text="Entrar", command=self.login).grid(row=3, column=0, columnspan=2, pady=10)

    # Realiza login ou cadastro
    def login(self):
        email = self.email_entry.get().strip()
        nome = self.nome_entry.get().strip()
        tipo = self.tipo_var.get().strip()
        try:
            self.usuario_logado = self.controller.cadastrar_usuario(nome, email, tipo)
            self.tela_principal()  # Vai para a tela principal após login
        except ValueError as e:
            messagebox.showerror("Erro", str(e))

    # Tela principal com abas dependendo do tipo de usuário
    def tela_principal(self):
        for widget in self.winfo_children():
            widget.destroy()

        notebook = ttk.Notebook(self)
        notebook.pack(expand=True, fill='both')

        tipo = self.usuario_logado.tipo

        if tipo == "locador":
            # Abas para locador
            frame1 = ttk.Frame(notebook)
            notebook.add(frame1, text="Cadastro de Imóvel")
            self.interface_cadastro_imovel(frame1)

            frame2 = ttk.Frame(notebook)
            notebook.add(frame2, text="Aprovar Reservas")
            self.interface_aprovar_reservas(frame2)

            frame3 = ttk.Frame(notebook)
            notebook.add(frame3, text="Avaliações Recebidas")
            self.interface_avaliacoes_recebidas(frame3)

        elif tipo == "locatario":
            # Abas para locatário
            frame1 = ttk.Frame(notebook)
            notebook.add(frame1, text="Buscar e Reservar")
            self.interface_buscar_reservar(frame1)

            frame2 = ttk.Frame(notebook)
            notebook.add(frame2, text="Avaliar Imóvel")
            self.interface_avaliar(frame2)

            frame3 = ttk.Frame(notebook)
            notebook.add(frame3, text="Minhas Avaliações")
            self.interface_avaliacoes_feitas(frame3)

        # Botão para sair da conta
        tk.Button(self, text="Sair", command=self.tela_login).pack(pady=5)

    # Interface para locador cadastrar imóvel
    def interface_cadastro_imovel(self, frame):
        # Campos do formulário
        ttk.Label(frame, text="Título:").pack()
        titulo = ttk.Entry(frame)
        titulo.pack()
        ttk.Label(frame, text="Descrição:").pack()
        descricao = ttk.Entry(frame)
        descricao.pack()
        ttk.Label(frame, text="Endereço:").pack()
        endereco = ttk.Entry(frame)
        endereco.pack()
        ttk.Label(frame, text="Valor da diária:").pack()
        valor = ttk.Entry(frame)
        valor.pack()

        ttk.Label(frame, text="Disponível de (YYYY-MM-DD):").pack()
        disponivel_inicio = ttk.Entry(frame)
        disponivel_inicio.pack()
        ttk.Label(frame, text="Disponível até (YYYY-MM-DD):").pack()
        disponivel_fim = ttk.Entry(frame)
        disponivel_fim.pack()


        # Ação do botão cadastrar
        def cadastrar():
            try:
                self.controller.cadastrar_imovel(
                    self.usuario_logado.email,
                    titulo.get(), descricao.get(), endereco.get(), float(valor.get()),
                    disponivel_inicio.get(), disponivel_fim.get()
                )                    
                self.usuario_logado.email, titulo.get(), descricao.get(), endereco.get(), float(valor.get())
                messagebox.showinfo("Sucesso", "Imóvel cadastrado.")
            except Exception as e:
                messagebox.showerror("Erro", f"Detalhe: {str(e)}")

        ttk.Button(frame, text="Cadastrar Imóvel", command=cadastrar).pack(pady=10)

    # Interface para locatário buscar imóveis e fazer reservas
    def interface_buscar_reservar(self, frame):
        # Filtros
        ttk.Label(frame, text="Filtro (local):").pack()
        local = ttk.Entry(frame)
        local.pack()
        ttk.Label(frame, text="Preço mínimo:").pack()
        preco_min = ttk.Entry(frame)
        preco_min.pack()
        ttk.Label(frame, text="Preço máximo:").pack()
        preco_max = ttk.Entry(frame)
        preco_max.pack()
        ttk.Label(frame, text="Entrada (YYYY-MM-DD):").pack()
        entrada = ttk.Entry(frame)
        entrada.pack()
        ttk.Label(frame, text="Saída (YYYY-MM-DD):").pack()
        saida = ttk.Entry(frame)
        saida.pack()

        lista = tk.Listbox(frame, width=100)
        lista.pack()

        # Buscar imóveis com base nos filtros
        def buscar():
            lista.delete(0, tk.END)
            try:
                resultados = self.controller.buscar_imoveis(
                    local.get(),
                    float(preco_min.get() or 0),
                    float(preco_max.get() or 99999),
                    entrada.get()
                )

                for i, im in resultados:
                    lista.insert(tk.END, f"{i}: {im.titulo} - {im.endereco} - R$ {im.valor_diaria}")
            except:
                messagebox.showerror("Erro", "Verifique os filtros.")

        # Solicitar reserva para imóvel selecionado
        def reservar():
            sel = lista.curselection()
            if not sel:
                return
            idx = int(lista.get(sel[0]).split(":")[0])
            try:
                self.controller.solicitar_reserva(
                    self.usuario_logado.email, idx, entrada.get(), saida.get()
                )
                messagebox.showinfo("Sucesso", "Reserva solicitada.")
            except Exception as e:
                messagebox.showerror("Erro", str(e))

        ttk.Button(frame, text="Buscar", command=buscar).pack()
        ttk.Button(frame, text="Reservar", command=reservar).pack()

    # Interface para o locador aprovar ou recusar reservas pendentes
    def interface_aprovar_reservas(self, frame):
        lista = tk.Listbox(frame, width=100)
        lista.pack()

        # Atualiza a lista com reservas pendentes
        def atualizar():
            lista.delete(0, tk.END)
            for i, r in self.controller.get_reservas_pendentes_para_locador(self.usuario_logado.email):
                im = self.controller.imoveis[r.imovel]
                lista.insert(tk.END, f"{i}: {im.titulo} - {r.data_inicio} a {r.data_fim}")

        def aprovar():
            sel = lista.curselection()
            if not sel:
                return
            idx = int(lista.get(sel[0]).split(":")[0])
            self.controller.aprovar_reserva(idx)
            atualizar()

        def recusar():
            sel = lista.curselection()
            if not sel:
                return
            idx = int(lista.get(sel[0]).split(":")[0])
            self.controller.recusar_reserva(idx)
            atualizar()

        ttk.Button(frame, text="Atualizar", command=atualizar).pack()
        ttk.Button(frame, text="Aprovar", command=aprovar).pack()
        ttk.Button(frame, text="Recusar", command=recusar).pack()

    # Interface para o locatário avaliar imóveis após estadia
    def interface_avaliar(self, frame):
        lista = tk.Listbox(frame, width=100)
        lista.pack()
        comentario = ttk.Entry(frame, width=100)
        comentario.pack()
        nota = tk.IntVar(value=5)
        ttk.Spinbox(frame, from_=1, to=5, textvariable=nota).pack()

        # Atualiza com reservas que ainda podem ser avaliadas
        def atualizar():
            lista.delete(0, tk.END)
            for i, r in self.controller.get_reservas_para_avaliar(self.usuario_logado.email):
                im = self.controller.imoveis[r.imovel]
                lista.insert(tk.END, f"{i}: {im.titulo} - {r.data_inicio} a {r.data_fim}")

        # Envia a avaliação
        def avaliar():
            sel = lista.curselection()
            if not sel:
                return
            idx = int(lista.get(sel[0]).split(":")[0])
            try:
                self.controller.avaliar_imovel(
                    self.usuario_logado.email, idx, nota.get(), comentario.get()
                )
                messagebox.showinfo("Sucesso", "Avaliação enviada.")
                atualizar()
            except Exception as e:
                messagebox.showerror("Erro", str(e))

        ttk.Button(frame, text="Atualizar", command=atualizar).pack()
        ttk.Button(frame, text="Avaliar", command=avaliar).pack()

    # Interface para o locador ver as avaliações recebidas
    def interface_avaliacoes_recebidas(self, frame):
        lista = tk.Listbox(frame, width=100)
        lista.pack()
        for im, a in self.controller.get_avaliacoes_do_locador(self.usuario_logado.email):
            lista.insert(tk.END, f"{im.titulo} - Nota: {a.nota} - {a.comentario}")

    # Interface para o locatário ver as avaliações que já fez
    def interface_avaliacoes_feitas(self, frame):
        lista = tk.Listbox(frame, width=100)
        lista.pack()
        def atualizar():
            lista.delete(0, tk.END)
            for im, a in self.controller.get_avaliacoes_feitas(self.usuario_logado.email):
                lista.insert(tk.END, f"{im.titulo} - Nota: {a.nota} - {a.comentario}")
        ttk.Button(frame, text="Atualizar", command=atualizar).pack()
        atualizar()

# Inicializa o sistema gráfico
if __name__ == "__main__":
    app = App()
    app.mainloop()
