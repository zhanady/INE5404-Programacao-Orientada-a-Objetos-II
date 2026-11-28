# Define a classe Filme, que representa um filme com nome, gênero e data de lançamento
class Filme:
    # Método construtor: é chamado automaticamente ao criar um novo objeto Filme
    def __init__(self, nome, genero, data_lancamento):
        self.nome = nome  # Atribui o nome do filme ao atributo da instância
        self.genero = genero  # Atribui o gênero do filme ao atributo da instância
        self.data_lancamento = data_lancamento  # Atribui a data de lançamento ao atributo da instância

    # Método que converte o objeto Filme em um dicionário (útil para salvar em JSON)
    def to_dict(self):
        return {
            "nome": self.nome,  # Chave "nome" com o valor do atributo self.nome
            "genero": self.genero,  # Chave "genero" com o valor do atributo self.genero
            "data_lancamento": self.data_lancamento  # Chave "data_lancamento" com o valor do atributo correspondente
        }
