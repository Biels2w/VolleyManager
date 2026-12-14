import json
from times import buscar_time

def salvar_dados(times, partidas):

    partidas_salvas = []

    for partida in partidas:

        partidas_salvas.append({
            "id": partida["id"],
            "time_a": partida["time_a"]["nome"],
            "time_b": partida["time_b"]["nome"],
            "sets_a": partida["sets_a"],
            "sets_b": partida["sets_b"],
            "status": partida["status"]
        })

    dados = {
        "times": times,
        "partidas": partidas_salvas
    }

    with open("campeonato.json", "w", encoding="utf-8") as arquivo:

        json.dump(
            dados,
            arquivo,
            ensure_ascii=False,
            indent=4
        )

#==============================================================================================================================

def carregar_dados():

    try:

        with open(
            "campeonato.json", "r", encoding="utf-8"
        ) as arquivo:

            dados = json.load(arquivo)

    except FileNotFoundError:

        return [], []

    times = dados["times"]
    partidas = []

    for partida_salva in dados["partidas"]:

        time_a = buscar_time(
            times, partida_salva["time_a"]
        )

        time_b = buscar_time(
            times, partida_salva["time_b"]
        )

        if not time_a or not time_b:
            raise ValueError(
                "Existem partidas vinculadas a times inexistentes."
            )

        partida = {
            "id": partida_salva["id"],
            "time_a": time_a,
            "time_b": time_b,
            "sets_a": partida_salva["sets_a"],
            "sets_b": partida_salva["sets_b"],
            "status": partida_salva["status"]
        }

        partidas.append(partida)

    return times, partidas

#==============================================================================================================================