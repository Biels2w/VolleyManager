from times import buscar_time
from classificacao import gerar_classificacao


def exibir_estatisticas(times, partidas, nome_time):

    time = buscar_time(times, nome_time)

    if not time:
        print("Time não encontrado.")
        return

    classificacao = gerar_classificacao(times, partidas)

    for dados in classificacao:

        if dados["nome"] == time["nome"]:

            jogos = dados["jogos"]
            vitorias = dados["vitorias"]

            if jogos > 0:
                aproveitamento = (vitorias / jogos) * 100
            else:
                aproveitamento = 0

            saldo_sets = (
                dados["sets_vencidos"]
                - dados["sets_perdidos"]
            )

            print("\n===== ESTATÍSTICAS =====")
            print(f"Time: {dados['nome']}")
            print(f"Jogadores: {len(time['jogadores'])}")
            print(f"Partidas: {jogos}")
            print(f"Vitórias: {vitorias}")
            print(f"Derrotas: {dados['derrotas']}")
            print(f"Pontos: {dados['pontos']}")
            print(f"Sets vencidos: {dados['sets_vencidos']}")
            print(f"Sets perdidos: {dados['sets_perdidos']}")
            print(f"Saldo de sets: {saldo_sets}")
            print(f"Aproveitamento: {aproveitamento:.2f}%")

            return