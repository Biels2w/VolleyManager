from src.partidas import validar_resultado


def test_resultado_valido():

    assert validar_resultado(3, 0) is True
    assert validar_resultado(3, 1) is True
    assert validar_resultado(3, 2) is True
    assert validar_resultado(2, 3) is True


def test_resultado_invalido():

    assert validar_resultado(3, 3) is False
    assert validar_resultado(2, 2) is False
    assert validar_resultado(4, 1) is False
    assert validar_resultado(-1, 3) is False