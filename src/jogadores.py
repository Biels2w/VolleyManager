from src.times import buscar_time


# CADASTRAR JOGADOR
# ======================================================================

def cadastrar_jogador(times, nome_time, nome_jogador):
    nome_jogador = nome_jogador.strip()

    if not nome_jogador:
        print("Insira um nome para realizar o cadastro.")
        return

    time_encontrado = buscar_time(times, nome_time)

    if not time_encontrado:
        print(f"O time '{nome_time}' não está cadastrado.")
        return

    # Verifica se o jogador já está cadastrado no time
    jogador_existente = buscar_jogador(times, nome_time, nome_jogador)

    if jogador_existente:
        print(f"O jogador '{nome_jogador}' já está cadastrado neste time.")
        return

    # Adiciona o jogador à lista de jogadores do time
    time_encontrado["jogadores"].append({"nome": nome_jogador})

    print(f"Jogador '{nome_jogador}' cadastrado no time '{time_encontrado['nome']}'!")


# LISTAR JOGADORES
# ======================================================================

def listar_jogadores(times, nome_time):
    time_encontrado = buscar_time(times, nome_time)

    if not time_encontrado:
        print(f"O time '{nome_time}' não está cadastrado.")
        return

    if not time_encontrado["jogadores"]:
        print(f"O time '{time_encontrado['nome']}' não tem jogadores cadastrados.")
        return

    print(f"\nJogadores do time '{time_encontrado['nome']}':")

    for indice, jogador in enumerate(time_encontrado["jogadores"], 1):
        print(f"{indice} - {jogador['nome']}")


# BUSCAR JOGADOR
# ======================================================================

def buscar_jogador(times, nome_time, nome_jogador):
    nome_jogador = nome_jogador.strip()

    if not nome_jogador:
        return None

    time_encontrado = buscar_time(times, nome_time)

    if not time_encontrado:
        return None

    # Percorre os jogadores do time
    for jogador in time_encontrado["jogadores"]:
        if nome_jogador.lower() == jogador["nome"].lower():
            return jogador

    return None


# REMOVER JOGADOR
# ======================================================================

def remover_jogador(times, nome_time, nome_jogador):
    nome_jogador = nome_jogador.strip()

    if not nome_jogador:
        print("Insira o nome do jogador que deseja remover.")
        return

    time_encontrado = buscar_time(times, nome_time)

    if not time_encontrado:
        print(f"O time '{nome_time}' não está cadastrado.")
        return

    jogador_encontrado = buscar_jogador(times, nome_time, nome_jogador)

    if not jogador_encontrado:
        print(f"O jogador '{nome_jogador}' não está cadastrado neste time.")
        return

    # Remove o jogador da lista
    time_encontrado["jogadores"].remove(jogador_encontrado)

    print(
        f"O jogador '{jogador_encontrado['nome']}' "
        f"foi removido do time '{time_encontrado['nome']}'."
    )


# EDITAR JOGADOR
# ======================================================================

def editar_jogador(times, nome_time, nome_atual, novo_nome):
    nome_atual = nome_atual.strip()
    novo_nome = novo_nome.strip()

    if not nome_atual:
        print("Insira o nome atual do jogador.")
        return

    if not novo_nome:
        print("O novo nome não pode estar vazio.")
        return

    time_encontrado = buscar_time(times, nome_time)

    if not time_encontrado:
        print(f"O time '{nome_time}' não está cadastrado.")
        return

    jogador_encontrado = buscar_jogador(times, nome_time, nome_atual)

    if not jogador_encontrado:
        print(f"O jogador '{nome_atual}' não está cadastrado neste time.")
        return

    jogador_existente = buscar_jogador(times, nome_time, novo_nome)

    # Impede que dois jogadores do mesmo time tenham o mesmo nome
    if jogador_existente and jogador_existente is not jogador_encontrado:
        print("Já existe um jogador com esse nome neste time.")
        return

    nome_anterior = jogador_encontrado["nome"]

    # Atualiza o nome do jogador
    jogador_encontrado["nome"] = novo_nome

    print(f"O jogador '{nome_anterior}' foi atualizado para '{novo_nome}'.")