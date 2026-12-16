from copy import deepcopy

import pytest

from src.partidas import (
    cadastrar_partida, buscar_partida, remover_partida, registrar_resultado,
    validar_resultado, listar_partidas,
)


@pytest.mark.parametrize("sets_a,sets_b", [
    (3, 0), (3, 1), (3, 2), (0, 3), (1, 3), (2, 3),
])
def test_todos_os_placares_validos(sets_a, sets_b):
    assert validar_resultado(sets_a, sets_b) is True


@pytest.mark.parametrize("sets_a,sets_b", [
    (3, 3), (2, 2), (0, 0), (4, 1), (-1, 3), (3, -1),
    (3.0, 1), (3, 1.5), (True, 3), (3, False), ("3", 0),
    (3, "2"), (None, 3), ([], 3), (3, {}),
])
def test_rejeitar_placares_invalidos_sem_excecao(sets_a, sets_b):
    assert validar_resultado(sets_a, sets_b) is False


@pytest.fixture
def campeonato():
    times = [{"nome": "Minas", "jogadores": []},
            {"nome": "Cruzeiro", "jogadores": []}]
    partidas = []
    cadastrar_partida(times, partidas, "Minas", "Cruzeiro")
    return times, partidas


@pytest.mark.parametrize("nome_a,nome_b", [
    ("Minas", " minas "), ("Ausente", "Cruzeiro"), ("Minas", ""),
])
def test_cadastro_invalido_nao_cria_partida(campeonato, nome_a, nome_b):
    times, partidas = campeonato
    antes = deepcopy(partidas)
    cadastrar_partida(times, partidas, nome_a, nome_b)
    assert partidas == antes


def test_ids_unicos_com_lacunas_e_confrontos_repetidos(campeonato):
    times, partidas = campeonato
    cadastrar_partida(times, partidas, "Cruzeiro", "Minas")
    remover_partida(partidas, 1)
    cadastrar_partida(times, partidas, "Minas", "Cruzeiro")
    assert [partida["id"] for partida in partidas] == [2, 3]
    assert partidas[1]["time_a"] is times[0]
    assert partidas[1]["sets_a"] is None
    assert partidas[1]["status"] == "pendente"


@pytest.mark.parametrize("identificador", [True, False, 1.0, "1", None, -1, 0, 999])
def test_id_invalido_ou_ausente_nao_modifica_partidas(campeonato, identificador):
    _, partidas = campeonato
    antes = deepcopy(partidas)
    assert buscar_partida(partidas, identificador) is None
    registrar_resultado(partidas, identificador, 3, 0)
    remover_partida(partidas, identificador)
    assert partidas == antes


def test_corrigir_resultado_e_preservar_ultimo_valido(campeonato):
    _, partidas = campeonato
    registrar_resultado(partidas, 1, 3, 0)
    registrar_resultado(partidas, 1, 2, 3)
    antes = deepcopy(partidas)
    registrar_resultado(partidas, 1, 3, 3)
    assert partidas == antes
    assert (partidas[0]["sets_a"], partidas[0]["sets_b"]) == (2, 3)
    assert partidas[0]["status"] == "finalizada"


def test_listar_partidas_pendentes_finalizadas_e_vazias(campeonato, capsys):
    _, partidas = campeonato
    listar_partidas([])
    listar_partidas(partidas)
    registrar_resultado(partidas, 1, 3, 2)
    listar_partidas(partidas)
    saida = capsys.readouterr().out
    assert "Não existem partidas" in saida
    assert "Minas x Cruzeiro | Pendente" in saida
    assert "Minas 3 x 2 Cruzeiro" in saida
