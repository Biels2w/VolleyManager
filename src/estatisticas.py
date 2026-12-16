from src.times import buscar_time
from src.classificacao import gerar_classificacao


def calcular_estatisticas(times, partidas, nome_time):
    """Retorna as estatísticas do time ou None quando ele não existe."""
    time = buscar_time(times, nome_time)

    if not time:
        return None

    for dados in gerar_classificacao(times, partidas):
        if dados["nome"] == time["nome"]:
            dados["jogadores"] = len(time["jogadores"])

            dados["saldo_sets"] = (
                dados["sets_vencidos"] - dados["sets_perdidos"]
            )

            # Aproveitamento representa o percentual de vitórias.
            dados["aproveitamento"] = (
                dados["vitorias"] / dados["jogos"] * 100
                if dados["jogos"]
                else 0
            )

            return dados


def exibir_estatisticas(times, partidas, nome_time):
    dados = calcular_estatisticas(times, partidas, nome_time)

    if dados is None:
        print("Time não encontrado.")
        return

    print("\n===== ESTATÍSTICAS =====")
    print(f"Time: {dados['nome']}")
    print(f"Jogadores: {dados['jogadores']}")
    print(f"Partidas: {dados['jogos']}")
    print(f"Vitórias: {dados['vitorias']}")
    print(f"Derrotas: {dados['derrotas']}")
    print(f"Pontos: {dados['pontos']}")
    print(f"Sets vencidos: {dados['sets_vencidos']}")
    print(f"Sets perdidos: {dados['sets_perdidos']}")
    print(f"Saldo de sets: {dados['saldo_sets']}")
    print(f"Aproveitamento de vitórias: {dados['aproveitamento']:.2f}%")