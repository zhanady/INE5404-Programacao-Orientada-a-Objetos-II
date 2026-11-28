# Classe que representa uma avaliação feita por um locatário para um imóvel
class Avaliacao:
    def __init__(self, locatario_email, imovel_id, nota, comentario):
        self.locatario = locatario_email  # E-mail do locatário que fez a avaliação
        self.imovel = imovel_id           # ID ou índice do imóvel avaliado
        self.nota = nota                  # Nota dada ao imóvel (geralmente entre 1 e 5)
        self.comentario = comentario      # Comentário textual deixado pelo locatário

    # Método estático para verificar se o locatário já avaliou esse imóvel
    @staticmethod
    def ja_avaliou(locatario_email, imovel_id, todas_avaliacoes):
        # Retorna True se já existe uma avaliação feita pelo locatário para o mesmo imóvel
        return any(
            a.locatario == locatario_email and a.imovel == imovel_id
            for a in todas_avaliacoes
        )
