from src.times import buscar_time


def cadastrar_partida(times, partidas, nome_time_a, nome_time_b):

    time_a = buscar_time(times, nome_time_a)
    time_b = buscar_time(times, nome_time_b)

    if not time_a or not time_b:
        print("Um ou mais times não estão cadastrados.")
        return

    if time_a is time_b:
        print("Um time não pode jogar contra ele mesmo.")
        return

    id_partida = max(
        (partida["id"] for partida in partidas),
        default=0
    ) + 1

    partida = {
        "id": id_partida,
        "time_a": time_a,
        "time_b": time_b,
        "sets_a": None,
        "sets_b": None,
        "status": "pendente"
    }

    partidas.append(partida)

    print(
        f"Partida {id_partida} cadastrada: "
        f"{time_a['nome']} x {time_b['nome']}"
    )

#==============================================================================================================================

def listar_partidas(partidas):

    if not partidas:
        print("Não existem partidas cadastradas.")
        return

    for partida in partidas:

        time_a = partida["time_a"]["nome"]
        time_b = partida["time_b"]["nome"]

        if partida["status"] == "pendente":

            print(
                f"{partida['id']} - "
                f"{time_a} x {time_b} | Pendente"
            )

        else:

            print(
                f"{partida['id']} - "
                f"{time_a} {partida['sets_a']} x "
                f"{partida['sets_b']} {time_b}"
            )

#==============================================================================================================================

def buscar_partida(partidas, id_partida):
    if type(id_partida) is not int or id_partida <= 0:
        return None

    for partida in partidas:
        if partida["id"] == id_partida:
            return partida

    return None

#==============================================================================================================================

def remover_partida(partidas, id_partida):

    partida = buscar_partida(partidas, id_partida)

    if not partida:
        print("Partida não encontrada.")
        return

    partidas.remove(partida)

    print(f"Partida {id_partida} removida.")

#==============================================================================================================================

def validar_resultado(sets_a, sets_b):
    # Em Python, booleano também se comporta como inteiro(int).
    # Essa verificação impede aceitar True ou False como quantidade de sets.
    if type(sets_a) is not int or type(sets_b) is not int:
        return False

    if sets_a == 3 and 0 <= sets_b <= 2:
        return True

    if sets_b == 3 and 0 <= sets_a <= 2:
        return True

    return False

#==============================================================================================================================

def registrar_resultado(partidas, id_partida, sets_a, sets_b):

    partida = buscar_partida(partidas, id_partida)

    if not partida:
        print("Partida não encontrada.")
        return

    if not validar_resultado(sets_a, sets_b):
        print("Resultado inválido.")
        return

    partida["sets_a"] = sets_a
    partida["sets_b"] = sets_b
    partida["status"] = "finalizada"

    print("Resultado registrado com sucesso!")

#==============================================================================================================================