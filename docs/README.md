# Documentação do VolleyManager

Este documento apresenta a ideia do projeto, seu objetivo de aprendizagem,
as funcionalidades da primeira versão e as decisões que orientam o desenvolvimento.

## 1. Ideia do projeto

O VolleyManager é um sistema de gerenciamento de campeonatos de vôlei. A ideia
é reunir em um só programa o cadastro de times e jogadores, o registro das partidas
e a consulta dos resultados do campeonato.

O projeto foi desenvolvido por Gabriel de Oliveira Costa, estudante de Engenharia
de Software da PUC Minas, para praticar programação e construir um portfólio no
GitHub. O domínio do vôlei permite exercitar regras relacionadas entre si: um jogador
pertence a um time, uma partida envolve dois times e seu resultado altera a
classificação e as estatísticas.

A primeira versão funciona no terminal e utiliza Python procedural. O foco desta
etapa é compreender e aplicar a lógica antes de adicionar outras tecnologias.

## 2. Problema que o programa procura resolver

Organizar um campeonato exige manter cadastros consistentes e acompanhar os
resultados. Quando essas informações são atualizadas separadamente, podem surgir
erros como pontos calculados incorretamente, partidas vinculadas a times removidos
ou estatísticas que não refletem a correção de um resultado.

A proposta do VolleyManager é centralizar essas operações e calcular os números
do campeonato a partir das partidas registradas. Seu uso atual é educacional;
o projeto não foi apresentado como um sistema oficial de gestão de competições.

## 3. Objetivos

### Objetivo geral

Desenvolver um gerenciador de campeonatos de vôlei para aplicar conhecimentos
de lógica de programação e evoluir o projeto de maneira incremental.

### Objetivos específicos da V1

- Praticar funções, condicionais, laços, listas e dicionários.
- Implementar cadastro, consulta, edição e remoção de times e jogadores.
- Gerenciar partidas e validar seus resultados em sets.
- Calcular pontuação, classificação e estatísticas automaticamente.
- Salvar e recuperar informações em JSON.
- Tratar entradas inválidas e falhas de leitura ou gravação.
- Verificar o comportamento do programa com testes automatizados.
- Organizar o código em módulos e registrar alterações com Git.

## 4. Escopo e situação da V1

A lógica procedural da V1 está implementada e foi verificada com **151 testes
aprovados em 16/12/2026**, após a reorganização dos módulos em `src/` e dos dados
em `data/`.

Essa verificação corresponde ao comportamento coberto pela suíte. O número de
testes não representa cobertura de 100% nem garantia de ausência de defeitos.
A identificação final da release pode ser registrada separadamente por uma tag Git.

| Área | Funcionalidades implementadas |
| --- | --- |
| Times | Cadastrar, listar, buscar, editar e remover |
| Jogadores | Cadastrar, listar, buscar, editar e remover dentro de um time |
| Partidas | Cadastrar confrontos, listar, buscar por ID e remover |
| Resultados | Registrar e corrigir o placar agregado em sets |
| Classificação | Calcular e ordenar os totais dos times |
| Estatísticas | Consultar jogadores, jogos, vitórias, derrotas, pontos e sets |
| Persistência | Salvar e recuperar o campeonato em JSON |
| Interação | Menu no terminal, validações e mensagens de erro |

## 5. Regras de negócio

### 5.1. Times e jogadores

- Nomes não podem ficar vazios ou conter apenas espaços.
- Espaços no início e no final são removidos no cadastro e na edição.
- A busca e a comparação de nomes desconsideram diferenças entre maiúsculas e
  minúsculas; acentos continuam significativos.
- Não podem existir dois times com o mesmo nome.
- Não podem existir dois jogadores com o mesmo nome dentro do mesmo time.
- Times diferentes podem ter jogadores com o mesmo nome.
- A edição de um time preserva os vínculos das partidas que apontam para ele.
- Um time com partidas cadastradas não pode ser removido. Primeiro é necessário
  remover suas partidas, estejam elas pendentes ou finalizadas.

### 5.2. Partidas e resultados

- Uma partida exige dois times cadastrados e diferentes.
- Confrontos repetidos são permitidos, por exemplo para jogos de ida e volta.
- Cada partida recebe um ID inteiro positivo, único entre as partidas existentes.
- O próximo ID é o maior ID atual mais um. Se a partida de maior ID for excluída,
  esse número poderá ser reutilizado posteriormente.
- Uma partida nova fica com status `pendente`, sem placar.
- O formato adotado é melhor de cinco sets: o vencedor tem três sets e o perdedor
  tem zero, um ou dois.
- Quantidades de sets devem ser inteiros. Booleanos, números fracionários e outros
  tipos não são aceitos como placar.
- Um resultado válido muda o status para `finalizada`.
- Registrar outro resultado válido para o mesmo ID corrige o anterior.
- Uma tentativa inválida não substitui o último resultado válido.

### 5.3. Pontuação do campeonato

| Resultado em sets | Pontos do primeiro time | Pontos do segundo time |
| --- | ---: | ---: |
| 3 × 0 | 3 | 0 |
| 3 × 1 | 3 | 0 |
| 3 × 2 | 2 | 1 |
| 2 × 3 | 1 | 2 |
| 1 × 3 | 0 | 3 |
| 0 × 3 | 0 | 3 |

### 5.4. Classificação

Somente partidas finalizadas entram nos cálculos. A classificação segue os
critérios locais do projeto, nesta ordem:

1. Maior quantidade de pontos.
2. Maior quantidade de vitórias.
3. Maior saldo de sets, calculado por sets vencidos menos sets perdidos.
4. Nome em ordem alfabética, desconsiderando maiúsculas, para os empates restantes.

Esses critérios formam um regulamento simplificado do projeto. A V1 não afirma
reproduzir todos os critérios oficiais de classificação de uma competição de vôlei.

Os totais são recalculados a partir das partidas em cada consulta. Assim, corrigir
ou remover um resultado reflete na consulta seguinte, sem acumular pontos antigos.

### 5.5. Estatísticas

Para cada time, são apresentados quantidade atual de jogadores, jogos finalizados,
vitórias, derrotas, pontos, sets vencidos, sets perdidos e saldo de sets.

O aproveitamento representa o **percentual de vitórias**:

```text
aproveitamento = (vitórias / jogos finalizados) × 100
```

Quando não há jogos finalizados, o aproveitamento é zero. Ele não representa
o percentual dos pontos possíveis do campeonato.

## 6. Organização do projeto

| Caminho | Responsabilidade |
| --- | --- |
| `main.py` | Iniciar o programa chamando o menu |
| `src/menu.py` | Receber entradas e coordenar as operações |
| `src/times.py` | Gerenciar os times e suas validações |
| `src/jogadores.py` | Gerenciar os jogadores por time |
| `src/partidas.py` | Gerenciar confrontos e resultados |
| `src/classificacao.py` | Calcular pontos e gerar a tabela ordenada |
| `src/estatisticas.py` | Calcular e exibir os números de um time |
| `src/dados.py` | Validar, converter, salvar e recuperar os dados |
| `tests/` | Manter os testes automatizados |
| `data/` | Guardar o campeonato local em JSON |
| `docs/README.md` | Documentar a proposta e as decisões do projeto |
| `pytest.ini` | Configurar a descoberta dos testes e os imports |
| `.gitignore` | Ignorar caches e dados pessoais do campeonato |
| `README.md` | Apresentar o projeto e orientar seu uso inicial |

Os imports dos módulos usam o prefixo `src`, como em `from src.times import
buscar_time`. O ponto de entrada continua sendo o `main.py` na raiz.
O arquivo vazio `__init__.py`, quando utilizado para identificar o pacote, deve
ficar diretamente em `src/`, ao lado dos módulos, e não em uma segunda pasta `src`.

As pastas `__pycache__` e `.pytest_cache` são geradas automaticamente e ficam
ignoradas pelo Git.

## 7. Estruturas de dados e persistência

Os times são armazenados em uma lista de dicionários. Cada time contém seu nome
e uma lista de jogadores:

```python
{"nome": "Minas", "jogadores": [{"nome": "Gabriel"}]}
```

As partidas também são dicionários dentro de uma lista. Durante a execução,
`time_a` e `time_b` apontam para os próprios dicionários dos times cadastrados.
Isso permite que uma alteração no nome seja refletida nas partidas vinculadas.

No JSON, cada vínculo é representado pelo nome do time. Na recuperação, o programa
procura os times e reconstrói as referências. O formato contém duas listas
principais: `times` e `partidas`.

O arquivo padrão é `data/campeonato.json`, localizado a partir do caminho do
programa, independentemente da pasta em que o terminal foi aberto.
Caso a pasta de destino não exista, ela é criada na gravação.

Antes de recuperar ou salvar, o programa verifica nomes, duplicatas, listas,
IDs, vínculos, status e resultados. Arquivo inexistente inicia um campeonato vazio;
arquivo inválido impede a abertura, com uma mensagem, sem apagar seu conteúdo.

Na gravação, o JSON é escrito primeiro em um temporário na mesma pasta. O destino
é substituído somente após a escrita e a sincronização do temporário. Uma falha
antes dessa substituição preserva o arquivo anterior.

O menu salva após operações que podem alterar os dados e ao sair. Em falhas de
gravação, mantém as alterações na memória para permitir nova tentativa. EOF e
Ctrl+C durante a interação também provocam uma tentativa de salvamento antes
do encerramento. Se ela falhar, o programa informa que há alterações não gravadas.

O campeonato pessoal é ignorado pelo Git. Para preservar dados de uso real,
é necessário manter cópias de segurança próprias e utilizar uma instância do
programa por arquivo.

## 8. Execução e testes

Ambiente verificado: **Windows, Python 3.12.0 e Pytest 9.2.0**.
O aplicativo utiliza a biblioteca padrão do Python. O Pytest é necessário apenas
para executar a suíte de testes.

Na raiz do projeto, execute:

```powershell
python main.py
```

Para instalar o Pytest e executar os testes:

```powershell
python -m pip install pytest
python -m pytest -v
```

### 8.1. O que a suíte verifica

| Arquivo | Principais verificações |
| --- | --- |
| `test_times.py` | Cadastro, duplicatas, busca e remoção de times |
| `test_jogadores.py` | Cadastro, busca e remoção de jogadores |
| `test_partidas.py` | Placares válidos e inválidos |
| `test_classificacao.py` | Pontuação e classificação em casos básicos |
| `test_crud.py` | Edição, nomes inválidos, ausências, vínculos e listagens |
| `test_fluxo_partidas.py` | IDs, tipos inválidos, confrontos, correção e remoção |
| `test_campeonato.py` | Desempates, recálculo, estatísticas e preservação dos dados |
| `test_dados.py` | Recuperação, referências, acentos, conteúdo inválido e falhas de gravação |
| `test_menu.py` | Opções, erros, interrupções e execução real do programa em subprocesso |

Os testes usam arquivos temporários e simulações de falha. O teste de execução
real copia o programa para uma pasta temporária para preservar os dados pessoais.
Parte dos 151 casos é produzida por parametrização: uma mesma verificação é
executada com diferentes entradas.

### 8.2. Uso de inteligência artificial nos testes

Os testes automatizados foram elaborados com auxílio de inteligência artificial,
por meio do **ChatGPT Work**, e passaram por revisão do desenvolvedor. A revisão
considerou a adequação dos cenários às funcionalidades do projeto, sua execução
e os resultados apresentados. O processo também contou com apoio da ferramenta
na análise de falhas e na verificação das correções.

A suíte foi executada novamente após a reorganização das pastas, com **151 testes
aprovados em 16/12/2026**. O uso da IA como apoio foi acompanhado de revisão e
validação por execução; não substitui a responsabilidade do desenvolvedor por
compreender os testes, as regras do projeto e suas limitações.

### 8.3. Rotina de verificação

Antes de concluir uma alteração, executar a suíte e verificar falhas. Mudanças de
pasta ou imports também precisam ser testadas. Novas regras devem receber casos
relevantes de sucesso, rejeição e preservação do estado anterior.

## 9. Decisões de desenvolvimento

- Preservar as funcionalidades corretas em vez de reescrever todo o projeto.
- Usar funções e estruturas de dados acessíveis a quem está aprendendo Python.
- Manter nomes de funções e variáveis em português.
- Concentrar regras na lógica responsável, como a proteção de remoção de times.
- Separar cálculo e exibição das estatísticas para facilitar a verificação.
- Recalcular números a partir das partidas, evitando totais acumulados desatualizados.
- Validar o JSON antes de entregar os dados ao restante do programa.
- Manter alterações pequenas, com testes e commits em português.

## 10. Limitações conhecidas

- Os resultados registram apenas a quantidade de sets; os pontos de cada set
  não são coletados nem validados.
- A V1 não implementa súmula, W.O., datas, fases, escalação ou geração automática
  de tabela de confrontos.
- Os desempates são locais e simplificados; não representam todo regulamento oficial.
- Os jogadores possuem apenas nome, sem identificação única ou estatísticas individuais.
- O armazenamento em JSON não possui controle de concorrência entre instâncias.
- A interface é de terminal, sem usuários, autenticação ou publicação web.
- Não foi medida cobertura percentual nem executada uma matriz de sistemas e
  versões diferentes de Python.

## 11. Possíveis próximas etapas

A V1 encerra o escopo de lógica procedural em Python. O roadmap do projeto prevê
estudar orientação a objetos, armazenamento em SQLite, API com Flask e interface
web em versões posteriores. Essas possibilidades ainda não fazem parte da V1.

Cada nova etapa deverá ter objetivo definido e preservar o comportamento existente
por meio dos testes. Antes de ampliar o escopo, a documentação e os comandos de
execução devem acompanhar a estrutura real do repositório.

## 12. Responsabilidade e autoria

**Autor e responsável pelo projeto:** Gabriel de Oliveira Costa, estudante de
Engenharia de Software da PUC Minas.

O projeto é desenvolvido como prática de programação e portfólio. Ferramentas de
apoio podem auxiliar na implementação, revisão, testes e documentação. As decisões
e a compreensão do funcionamento devem permanecer sob responsabilidade do autor.

**Última verificação registrada nesta documentação:** 16/12/2026.
