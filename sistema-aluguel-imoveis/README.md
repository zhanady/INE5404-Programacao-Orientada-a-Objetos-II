SISTEMA DE ALUGUEL DE IMÓVEIS (PYTHON + TKINTER)
--------------------------------------------------

COMO RODAR
-------------
1. É necessário ter o Python 3 instalado.
2. Rode o sistema com o comando dentro da pasta:

   python main.py

3. A interface gráfica abrirá com a tela de login/cadastro.
4. Escolha o tipo de usuário e explore as funcionalidades.


SOBRE O SISTEMA
----------------
Este sistema foi desenvolvido para gerenciar o aluguel de imóveis.
Ele permite o cadastro de usuários (locador e locatário), imóveis, reservas e avaliações,
com validações para datas e regras específicas de negócio.

FUNCIONALIDADES
------------------
1. LOGIN/CADASTRO
   - Usuários são identificados por e-mail.
   - Um e-mail não pode ser usado para dois tipos diferentes de usuário.
   - Dois tipos de usuários: LOCADOR e LOCATÁRIO.

2. LOCADOR PODE:
   - Cadastrar imóveis com título, descrição, endereço, valor da diária e disponibilidade.
   - Visualizar e aprovar ou recusar reservas feitas por locatários.
   - Visualizar as avaliações recebidas nos seus imóveis.

3. LOCATÁRIO PODE:
   - Buscar imóveis por localização e faixa de preço.
   - Selecionar período desejado (entrada e saída).
   - Solicitar reserva (o sistema valida conflitos de data automaticamente).
   - Avaliar imóveis onde já se hospedou (apenas após a data de saída).
   - Ver todas as avaliações feitas por ele.

ESTRUTURA DO PROJETO
------------------------
- main.py
    Interface gráfica com Tkinter (menu em abas para locador ou locatário).
- controller.py
    Coordena as interações entre a interface e as regras de negócio.
- models/
    ├── usuario.py     → classe Usuario
    ├── imovel.py      → classe Imovel
    ├── reserva.py     → classe Reserva
    └── avaliacao.py   → classe Avaliacao

Cada classe encapsula suas funcionalidades, por exemplo:
  - Imóvel tem o método de filtro.
  - Reserva verifica conflitos e aprovações.
  - Avaliação impede avaliações duplicadas.

REGRAS IMPORTANTES
----------------------
- Não é possível avaliar um imóvel antes da data de saída.
- Não é possível fazer reservas que se sobrepõem a reservas aprovadas.
- Locadores só podem aprovar reservas sem conflito com outras já aprovadas.
- Avaliações são únicas por locatário por imóvel.


