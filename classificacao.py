def calcular_pontos(sets_a, sets_b):

    if sets_a == 3:

        if sets_b == 2:
            return 2, 1

        return 3, 0

    if sets_b == 3:

        if sets_a == 2:
            return 1, 2

        return 0, 3

    return 0, 0

#==============================================================================================================================

def gerar_classificacao(times, partidas):

    classificacao = {}

    for time in times:

        classificacao[time["nome"]] = {
            "nome": time["nome"],
            "pontos": 0,
            "jogos": 0,
            "vitorias": 0,
            "derrotas": 0,
            "sets_vencidos": 0,
            "sets_perdidos": 0
        }

    for partida in partidas:

        if partida["status"] != "finalizada":
            continue

        nome_a = partida["time_a"]["nome"]
        nome_b = partida["time_b"]["nome"]

        sets_a = partida["sets_a"]
        sets_b = partida["sets_b"]

        time_a = classificacao[nome_a]
        time_b = classificacao[nome_b]

        pontos_a, pontos_b = calcular_pontos(
            sets_a, sets_b
        )

        time_a["pontos"] += pontos_a
        time_b["pontos"] += pontos_b

        time_a["jogos"] += 1
        time_b["jogos"] += 1

        time_a["sets_vencidos"] += sets_a
        time_a["sets_perdidos"] += sets_b

        time_b["sets_vencidos"] += sets_b
        time_b["sets_perdidos"] += sets_a

        if sets_a > sets_b:

            time_a["vitorias"] += 1
            time_b["derrotas"] += 1

        else:

            time_b["vitorias"] += 1
            time_a["derrotas"] += 1

    return list(classificacao.values())

#==============================================================================================================================

def ordenar_classificacao(classificacao):

    return sorted(
        classificacao,
        key=lambda time: (
            time["pontos"],
            time["vitorias"],
            time["sets_vencidos"] - time["sets_perdidos"]
        ),
        reverse=True
    )

#==============================================================================================================================

