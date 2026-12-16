from partidas import validar_resultado

def calcular_pontos(sets_a, sets_b):

    if not validar_resultado(sets_a, sets_b):
        raise ValueError(
            "Placar inválido: o vencedor precisa de 3 sets "
            "e o perdedor de 0 a 2."
        )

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

    return ordenar_classificacao(list(classificacao.values()))

#==============================================================================================================================

def ordenar_classificacao(classificacao):
    return sorted(
        classificacao,
        key=lambda time: (
            -time["pontos"],
            -time["vitorias"],
            -(time["sets_vencidos"] - time["sets_perdidos"]),
            time["nome"].lower()
        )
    )

#==============================================================================================================================

def exibir_classificacao(times, partidas):

    if not times:
        print("Não existem times cadastrados.")
        return

    classificacao = gerar_classificacao(times, partidas)

    classificacao = ordenar_classificacao(classificacao)

    print("\n" + "=" * 76)
    print("CLASSIFICAÇÃO DO CAMPEONATO")
    print("=" * 76)

    print(
        f"{'POS':<5}"
        f"{'TIME':<22}"
        f"{'PTS':>6}"
        f"{'J':>6}"
        f"{'V':>6}"
        f"{'D':>6}"
        f"{'SV':>6}"
        f"{'SP':>6}"
    )

    print("-" * 76)

    for posicao, time in enumerate(classificacao, 1):

        print(
            f"{posicao:<5}"
            f"{time['nome']:<22}"
            f"{time['pontos']:>6}"
            f"{time['jogos']:>6}"
            f"{time['vitorias']:>6}"
            f"{time['derrotas']:>6}"
            f"{time['sets_vencidos']:>6}"
            f"{time['sets_perdidos']:>6}"
        )

    print("=" * 76)

#==============================================================================================================================