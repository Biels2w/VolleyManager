from src.classificacao import (
    calcular_pontos,
    gerar_classificacao
)

from src.times import cadastrar_time

from src.partidas import (
    cadastrar_partida,
    registrar_resultado
)


def test_pontuacao():

    assert calcular_pontos(3, 0) == (3, 0)
    assert calcular_pontos(3, 1) == (3, 0)
    assert calcular_pontos(3, 2) == (2, 1)
    assert calcular_pontos(2, 3) == (1, 2)


def test_classificacao():

    times = []
    partidas = []

    cadastrar_time(times, "Minas")
    cadastrar_time(times, "Cruzeiro")

    cadastrar_partida(
        times, partidas, "Minas", "Cruzeiro"
    )

    registrar_resultado(partidas, 1, 3, 2)

    classificacao = gerar_classificacao(times, partidas)

    assert classificacao[0]["pontos"] == 2
    assert classificacao[1]["pontos"] == 1