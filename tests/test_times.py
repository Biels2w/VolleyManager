from src.times import (
    cadastrar_time,
    buscar_time,
    remover_time
)


def test_cadastrar_time():

    times = []

    cadastrar_time(times, "Minas")

    assert len(times) == 1
    assert times[0]["nome"] == "Minas"


def test_impedir_time_duplicado():

    times = []

    cadastrar_time(times, "Minas")
    cadastrar_time(times, "minas")

    assert len(times) == 1


def test_buscar_time():

    times = []

    cadastrar_time(times, "Minas")

    resultado = buscar_time(times, " minas ")

    assert resultado is not None
    assert resultado["nome"] == "Minas"


def test_remover_time():

    times = []

    cadastrar_time(times, "Minas")
    remover_time(times, "Minas", [])

    assert len(times) == 0