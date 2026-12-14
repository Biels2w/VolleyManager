from times import buscar_time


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