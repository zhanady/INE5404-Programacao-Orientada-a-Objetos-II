# INE5404 - Programação Orientada a Objetos II

Trabalhos e provas práticas em Python desenvolvidos na disciplina INE5404 (Programação Orientada a Objetos II) do curso de Ciência da Computação da UFSC, semestre 2025.1.

Outros projetos da disciplina estão em repositórios separados:

- [Projeto-final-de-POO-II](https://github.com/zhanady/Projeto-final-de-POO-II)
- [jogo_poker](https://github.com/zhanady/jogo_poker)

## Estrutura

| Pasta | Descrição |
|-------|-----------|
| `controle-financeiro-residencial/` | Registro de despesas por categoria, análise comparativa entre meses, alertas de aumento de gastos e geração de relatórios mensais em PDF. Organizado em models, views, controllers e reports. |
| `controle-nutricional/` | Cadastro de usuários e alimentos, registro de consumo diário, cálculo de metabolismo e geração de relatórios nutricionais, com persistência em SQLite. Possui versão em terminal (`main.py`) e com interface Tkinter (`main_tkinter.py`). |
| `prova2-catalogo-filmes/` | Prova 2: sistema de login e catálogo de filmes com interface Tkinter, busca na API OMDb e filmes adicionados manualmente salvos em JSON. |
| `sistema-aluguel-imoveis/` | Prova prática: sistema de aluguel de imóveis com interface Tkinter, cadastro de locadores e locatários, reservas com verificação de conflitos de datas e avaliações. Inclui o diagrama UML. |

Dependências externas:

- `controle-financeiro-residencial`: `fpdf`
- `prova2-catalogo-filmes`: `requests`, `Pillow` e uma chave da [API OMDb](https://www.omdbapi.com/apikey.aspx) na variável de ambiente `OMDB_API_KEY`

Usuários de teste do `prova2-catalogo-filmes` (definidos em `usuarios.json`): `usuario1` / `1234`, `usuario2` / `1234` e `admin` / `admin`.
