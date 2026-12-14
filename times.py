def cadastrar_time(times, nome):
    nome = nome.strip()

    if nome == "":
        print("Insira um nome para realizar o cadastro")
        return

    for time_cadastrado in times:
        if nome.lower() == time_cadastrado["nome"].lower():
            print(f"O time '{nome}' já está cadastrado")
            return

    time = {"nome": nome, "jogadores": []}
    times.append(time)
    print(f"Time '{nome}' cadastrado com sucesso!")

#================================================================================================

def listar_times(times):
    if not times:
        print("Não existe nenhum time cadastrado")
        return
    
    for indice, time in enumerate(times, 1):
        print(f"{indice} - {time['nome']}")

#================================================================================================

def buscar_time(times, nome):
    for buscar_nome_time in times:
        if nome.strip().lower() == buscar_nome_time["nome"].lower():
            return buscar_nome_time
    return None

#================================================================================================

def remover_time(times, nome):
    time_encontrado = buscar_time(times, nome)

    if time_encontrado:
        times.remove(time_encontrado)
        print(f"O time '{time_encontrado['nome']}' foi removido.")
    else:
        print(f"Time não encontrado! O time '{nome}' não está cadastrado. ")

#================================================================================================

def editar_time(times, nome_atual, novo_nome):

    novo_nome = novo_nome.strip()

    time_encontrado = buscar_time(times, nome_atual)

    if not time_encontrado:
        print("Time não encontrado.")
        return

    if not novo_nome:
        print("O novo nome não pode estar vazio.")
        return

    time_existente = buscar_time(times, novo_nome)

    if time_existente and time_existente is not time_encontrado:
        print("Já existe um time com esse nome.")
        return

    time_encontrado["nome"] = novo_nome

    print(f"Time atualizado para '{novo_nome}'.")