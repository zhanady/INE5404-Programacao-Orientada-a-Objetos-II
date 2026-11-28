# Importa as classes das entidades e datetime para validações de datas
from models.usuario import Usuario
from models.imovel import Imovel
from models.reserva import Reserva
from models.avaliacao import Avaliacao
from datetime import datetime

# Classe Controller: coordena as interações entre os dados e a interface gráfica
class Controller:
    def __init__(self):
        # Armazenam os dados do sistema em listas (em memória)
        self.usuarios = []
        self.imoveis = []
        self.reservas = []
        self.avaliacoes = []

    # Cadastra ou retorna usuário já existente (não permite duplicidade de tipo por e-mail)
    def cadastrar_usuario(self, nome, email, tipo):
        for u in self.usuarios:
            if u.mesmo_email(email):  # verifica se o email já existe
                if not u.mesmo_tipo(tipo):
                    raise ValueError(f"Email já cadastrado como {u.tipo}.")
                return u  # retorna o usuário já existente
        novo = Usuario(nome, email, tipo)
        self.usuarios.append(novo)
        return novo

    # Cria e adiciona um novo imóvel
    def cadastrar_imovel(self, locador_email, titulo, descricao, endereco, valor_diaria, disponivel_inicio, disponivel_fim):
        imovel = Imovel(locador_email, titulo, descricao, endereco, valor_diaria, disponivel_inicio, disponivel_fim)
        self.imoveis.append(imovel)

    # Busca imóveis que combinem com o filtro fornecido (local e faixa de preço)
    def buscar_imoveis(self, local, preco_min, preco_max, data_entrada):
        from datetime import datetime
        data = datetime.strptime(data_entrada, "%Y-%m-%d").date()
        resultado = []
        for i, im in enumerate(self.imoveis):
            if not im.combina_com_filtro(local, preco_min, preco_max):
                continue

            disp_ini = datetime.strptime(im.disponivel_inicio, "%Y-%m-%d").date()
            disp_fim = datetime.strptime(im.disponivel_fim, "%Y-%m-%d").date()
            if not (disp_ini <= data <= disp_fim):
                continue

            conflito = False
            for r in self.reservas:
                if r.imovel == i and r.status == "aprovada":
                    r_ini = datetime.strptime(r.data_inicio, "%Y-%m-%d").date()
                    r_fim = datetime.strptime(r.data_fim, "%Y-%m-%d").date()
                    if r_ini <= data < r_fim:
                        conflito = True
                        break
            if not conflito:
                resultado.append((i, im))
        return resultado

    # Solicita uma reserva: verifica datas e possíveis conflitos com reservas aprovadas
    def solicitar_reserva(self, locatario_email, imovel_id, entrada, saida):
        entrada_data = datetime.strptime(entrada, "%Y-%m-%d").date()
        saida_data = datetime.strptime(saida, "%Y-%m-%d").date()

        imovel = self.imoveis[imovel_id]
        disp_ini = datetime.strptime(imovel.disponivel_inicio, "%Y-%m-%d").date()
        disp_fim = datetime.strptime(imovel.disponivel_fim, "%Y-%m-%d").date()
        if entrada_data < disp_ini or saida_data > disp_fim:
            raise ValueError("As datas estão fora do período de disponibilidade do imóvel.")
        if entrada_data >= saida_data:
            raise ValueError("Datas inválidas.")  # entrada não pode ser após ou igual à saída

        nova = Reserva(locatario_email, imovel_id, entrada, saida)
        # Verifica se há conflito com outras reservas aprovadas
        for r in self.reservas:
            if nova.conflita_com(r):
                raise ValueError("Este imóvel já está reservado nesse período.")
        self.reservas.append(nova)

    # Retorna lista de reservas pendentes que podem ser aprovadas, feitas para imóveis do locador
    def get_reservas_pendentes_para_locador(self, locador_email):
        resultado = []
        for i, r in enumerate(self.reservas):
            im = self.imoveis[r.imovel]
            if im.locador == locador_email and r.status == "pendente" and r.pode_aprovar(self.reservas):
                resultado.append((i, r))
        return resultado

    # Aprova uma reserva (muda o status para "aprovada")
    def aprovar_reserva(self, index):
        self.reservas[index].aprovar()

    # Recusa uma reserva (muda o status para "recusada")
    def recusar_reserva(self, index):
        self.reservas[index].recusar()

    # Adiciona uma avaliação de um locatário para um imóvel, se ainda não tiver avaliado
    def avaliar_imovel(self, locatario_email, reserva_index, nota, comentario):
        r = self.reservas[reserva_index]
        # Verifica se o locatário já avaliou esse imóvel
        if Avaliacao.ja_avaliou(locatario_email, r.imovel, self.avaliacoes):
            raise ValueError("Você já avaliou este imóvel.")
        self.avaliacoes.append(Avaliacao(locatario_email, r.imovel, nota, comentario))

    # Retorna todas as avaliações recebidas pelos imóveis de um locador
    def get_avaliacoes_do_locador(self, locador_email):
        resultado = []
        for i, im in enumerate(self.imoveis):
            if im.locador == locador_email:
                for a in self.avaliacoes:
                    if a.imovel == i:
                        resultado.append((im, a))
        return resultado

    # Retorna todas as avaliações feitas por um locatário
    def get_avaliacoes_feitas(self, locatario_email):
        return [(self.imoveis[a.imovel], a) for a in self.avaliacoes if a.locatario == locatario_email]

    # Retorna reservas aprovadas (e já passadas) que ainda não foram avaliadas
    def get_reservas_para_avaliar(self, locatario_email):
        hoje = datetime.today().date()
        resultado = []
        for i, r in enumerate(self.reservas):
            if r.locatario == locatario_email and r.status == "aprovada":
                fim = datetime.strptime(r.data_fim, "%Y-%m-%d").date()
                if fim < hoje and not Avaliacao.ja_avaliou(locatario_email, r.imovel, self.avaliacoes):
                    resultado.append((i, r))
        return resultado
