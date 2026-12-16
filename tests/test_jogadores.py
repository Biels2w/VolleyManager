from src.times import cadastrar_time
from src.jogadores import (
    cadastrar_jogador,
    buscar_jogador,
    remover_jogador
)


def test_cadastrar_jogador():

    times = []

    cadastrar_time(times, "Minas")
    cadastrar_jogador(times, "Minas", "Gabriel")

    assert len(times[0]["jogadores"]) == 1


def test_buscar_jogador():

    times = []

    cadastrar_time(times, "Minas")
    cadastrar_jogador(times, "Minas", "Gabriel")

    jogador = buscar_jogador(
        times, "Minas", "Gabriel"
    )

    assert jogador["nome"] == "Gabriel"


def test_remover_jogador():

    times = []

    cadastrar_time(times, "Minas")
    cadastrar_jogador(times, "Minas", "Gabriel")

    remover_jogador(times, "Minas", "Gabriel")

    assert len(times[0]["jogadores"]) == 0