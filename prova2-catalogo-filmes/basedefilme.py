import json            # Para ler e salvar dados em arquivos JSON
import os              # Para verificar se o arquivo existe
import requests        # Para fazer requisições HTTP à API OMDB
from filme import Filme  # Importa a classe Filme usada para representar cada filme

# Classe responsável por gerenciar filmes locais e buscar na API OMDB
class BaseDeFilmes:
    def __init__(self, api_key, arquivo_local="filmes_adicionados.json"):
        self.api_key = api_key  # Chave da API OMDB
        self.arquivo_local = arquivo_local  # Nome do arquivo local com os filmes adicionados manualmente
        self.carregar_filmes_adicionados()  # Carrega os filmes salvos localmente

    # Carrega os filmes do arquivo JSON, se ele existir
    def carregar_filmes_adicionados(self):
        if os.path.exists(self.arquivo_local):  # Verifica se o arquivo existe
            with open(self.arquivo_local, 'r', encoding='utf-8') as f:
                dados = json.load(f)  # Lê os dados como dicionário
                # Converte cada dicionário em um objeto Filme
                self.filmes_adicionados = [Filme(**d) for d in dados]
        else:
            self.filmes_adicionados = []  # Se não existir, começa com lista vazia

    # Salva a lista de filmes adicionados manualmente no arquivo JSON
    def salvar_filmes_adicionados(self):
        with open(self.arquivo_local, 'w', encoding='utf-8') as f:
            json.dump([f.to_dict() for f in self.filmes_adicionados], f, indent=4)

    # Adiciona um novo filme manualmente e salva no arquivo
    def adicionar_filme(self, filme):
        self.filmes_adicionados.append(filme)  # Adiciona o filme à lista
        self.salvar_filmes_adicionados()       # Atualiza o arquivo JSON

    # Busca filmes pelo nome, gênero e data, tanto no JSON quanto na API OMDB
    def buscar_filmes(self, nome="", genero="", data="", pagina=1):
        resultados = []

        # 1. Busca nos filmes adicionados localmente (JSON)
        for f in self.filmes_adicionados:
            if (nome.lower() in f.nome.lower() and
                genero.lower() in f.genero.lower() and
                data in f.data_lancamento):
                resultados.append(f)

        # 2. Busca na API OMDB
        url = f"http://www.omdbapi.com/?apikey={self.api_key}&s={nome}&page={pagina}"
        try:
            resposta = requests.get(url)       # Faz a requisição
            dados = resposta.json()           # Converte a resposta em JSON

            if dados.get("Response") == "True":
                for item in dados["Search"]:
                    imdb_id = item.get("imdbID", "")
                    detalhes = self.buscar_detalhes_genero(imdb_id)
                    if not detalhes:
                        continue

                    # Ignora séries e outros tipos que não são "movie"
                    if detalhes.get("Type") != "movie":
                        continue

                    # Extrai título, ano e gênero
                    titulo = detalhes.get("Title", "")
                    ano = detalhes.get("Year", "")
                    genero_result = detalhes.get("Genre", "")

                    # Aplica filtros
                    if (genero.lower() in genero_result.lower() and data in ano):
                        # Evita duplicatas (compara com títulos já adicionados)
                        if not any(f.nome == titulo for f in resultados):
                            resultados.append(Filme(titulo, genero_result, ano))
            else:
                print("OMDB Erro:", dados.get("Error"))

        except Exception as e:
            print("Erro na requisição OMDB:", e)

        return resultados  # Retorna a lista final com os filmes encontrados

    # Busca os detalhes completos de um filme (usando o ID do IMDB)
    def buscar_detalhes_genero(self, imdb_id):
        try:
            url = f"http://www.omdbapi.com/?apikey={self.api_key}&i={imdb_id}"
            resposta = requests.get(url)
            return resposta.json()  # Retorna os detalhes como dicionário
        except:
            return {}  # Se falhar, retorna um dicionário vazio
