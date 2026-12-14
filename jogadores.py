from times import buscar_time

def cadastrar_jogador(times, nome_time, nome_jogador):
    nome_jogador = nome_jogador.strip()

    if nome_jogador == "":
        print("Insira um nome para realizar o cadastro")
        return

    time_encontrado = buscar_time(times, nome_time)

    if not time_encontrado:
        return print(f"O time {nome_time} não está cadastrado")

    for jogador in time_encontrado["jogadores"]:
        if nome_jogador.lower() == jogador["nome"].lower():
            print(f"O jogador '{nome_jogador}' já está cadastrado no time '{time_encontrado['nome']}'")
            return

    time_encontrado["jogadores"].append({"nome": nome_jogador})
    print(f"Jogador '{nome_jogador}' cadastrado no time '{time_encontrado['nome']}'!")

#==============================================================================================================================

def listar_jogadores(times, nome_time):
    time_encontrado = buscar_time(times, nome_time)

    if not time_encontrado:
        print(f"O time '{nome_time}' não está cadastrado")
        return

    if not time_encontrado["jogadores"]:
        print(f"O time '{time_encontrado['nome']}' não tem jogadores cadastrados")
        return

    print(f"Jogadores do time '{time_encontrado['nome']}':")
    for indice, jogador in enumerate(time_encontrado["jogadores"], 1):
        print(f"{indice} - {jogador['nome']}")

#==============================================================================================================================

def buscar_jogador(times, nome_time, nome_jogador):
    nome_jogador = nome_jogador.strip()

    if nome_jogador == "":
        print("Insira um nome para realizar a busca")
        return None

    time_encontrado = buscar_time(times, nome_time)

    if not time_encontrado:
        print(f"O time '{nome_time}' não está cadastrado.")
        return None

    for jogador in time_encontrado["jogadores"]:
        if nome_jogador.lower() == jogador["nome"].lower():
            return jogador

    return None

#==============================================================================================================================

def remover_jogador(times, nome_time, nome_jogador):

    time_encontrado = buscar_time(times, nome_time)

    if not time_encontrado:
        print(f"O time '{nome_time}' não está cadastrado.")
        return

    jogador_encontrado = buscar_jogador(
        times, nome_time, nome_jogador
    )

    if not jogador_encontrado:
        print(f"O jogador '{nome_jogador}' não está cadastrado.")
        return

    time_encontrado["jogadores"].remove(jogador_encontrado)

    print(
        f"O jogador '{jogador_encontrado['nome']}' "
        f"foi removido do time '{time_encontrado['nome']}'."
    )

#==============================================================================================================================

def editar_jogador(times, nome_time, nome_atual, novo_nome):

    novo_nome = novo_nome.strip()

    jogador = buscar_jogador(
        times, nome_time, nome_atual
    )

    if not jogador:
        print("Jogador não encontrado.")
        return

    if not novo_nome:
        print("O novo nome não pode estar vazio.")
        return

    jogador_existente = buscar_jogador(
        times, nome_time, novo_nome
    )

    if jogador_existente and jogador_existente is not jogador:
        print("Já existe um jogador com esse nome.")
        return

    jogador["nome"] = novo_nome

    print(f"Jogador atualizado para '{novo_nome}'.")

#==============================================================================================================================