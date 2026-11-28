from datetime import datetime

# Classe que representa uma reserva feita por um locatário para um imóvel
class Reserva:
    def __init__(self, locatario_email, imovel_id, data_inicio, data_fim):
        self.locatario = locatario_email  # E-mail do locatário que fez a reserva
        self.imovel = imovel_id           # Índice ou ID do imóvel reservado
        self.data_inicio = data_inicio    # Data de entrada no formato "YYYY-MM-DD"
        self.data_fim = data_fim          # Data de saída no formato "YYYY-MM-DD"
        self.status = "pendente"          # Status da reserva (padrão: pendente). Pode ser "aprovada" ou "recusada"

    # Retorna a data de início e fim da reserva como objetos datetime.date
    def intervalo(self):
        return (datetime.strptime(self.data_inicio, "%Y-%m-%d").date(),
                datetime.strptime(self.data_fim, "%Y-%m-%d").date())

    # Verifica se esta reserva conflita com outra (considerando somente reservas já aprovadas)
    def conflita_com(self, outra):
        if self.imovel != outra.imovel or outra.status != "aprovada":
            return False  # Só há conflito se for o mesmo imóvel e a outra já estiver aprovada
        i1, f1 = self.intervalo()  # Intervalo desta reserva
        i2, f2 = outra.intervalo() # Intervalo da outra reserva
        return not (f1 <= i2 or i1 >= f2)  # Conflito ocorre se os intervalos se sobrepõem

    # Verifica se esta reserva pode ser aprovada (ou seja, não conflita com nenhuma já aprovada)
    def pode_aprovar(self, todas_reservas):
        return not any(self.conflita_com(r) for r in todas_reservas if r != self)

    # Marca a reserva como aprovada
    def aprovar(self):
        self.status = "aprovada"

    # Marca a reserva como recusada
    def recusar(self):
        self.status = "recusada"
