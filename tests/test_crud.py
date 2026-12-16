from copy import deepcopy

import pytest

from src.times import cadastrar_time, buscar_time, editar_time, remover_time, listar_times
from src.jogadores import (
    cadastrar_jogador, buscar_jogador, editar_jogador, remover_jogador,
    listar_jogadores,
)
from src.partidas import cadastrar_partida, registrar_resultado


@pytest.fixture
def times():
    return [{"nome": "Minas", "jogadores": [{"nome": "Gabriel"}]},
            {"nome": "Cruzeiro", "jogadores": []}]


@pytest.mark.parametrize("nome", ["", "   ", " minas ", "MINAS"])
def test_rejeitar_cadastro_time_sem_alterar_lista(times, nome):
    antes = deepcopy(times)
    cadastrar_time(times, nome)
    assert times == antes


def test_normalizar_cadastro_e_busca():
    times = []
    cadastrar_time(times, "  São José  ")
    assert buscar_time(times, " SÃO JOSÉ ") is times[0]
    assert times[0] == {"nome": "São José", "jogadores": []}
    assert buscar_time(times, "ausente") is None


@pytest.mark.parametrize("atual,novo", [
    ("Minas", ""), ("Minas", "  "), ("Minas", " cruzeiro "),
    ("ausente", "Novo"),
])
def test_edicao_time_invalida_preserva_dados(times, atual, novo):
    antes = deepcopy(times)
    editar_time(times, atual, novo)
    assert times == antes


def test_editar_time_preserva_jogadores_e_referencias(times):
    partidas = []
    cadastrar_partida(times, partidas, "Minas", "Cruzeiro")
    editar_time(times, " minas ", "  MINAS  ")
    assert times[0]["nome"] == "MINAS"
    editar_time(times, "Minas", "  Minas BH  ")
    assert buscar_time(times, "Minas") is None
    assert partidas[0]["time_a"] is times[0]
    assert partidas[0]["time_a"]["nome"] == "Minas BH"
    assert times[0]["jogadores"] == [{"nome": "Gabriel"}]


@pytest.mark.parametrize("finalizada", [False, True])
def test_impedir_remocao_time_com_partidas(times, finalizada):
    partidas = []
    cadastrar_partida(times, partidas, "Minas", "Cruzeiro")
    if finalizada:
        registrar_resultado(partidas, 1, 3, 0)
    remover_time(times, "Minas", partidas)
    remover_time(times, "Cruzeiro", partidas)
    assert len(times) == 2
    remover_time(times, "Minas", [])
    assert len(times) == 1


def test_remover_time_inexistente(times):
    antes = deepcopy(times)
    remover_time(times, "Ausente", [])
    assert times == antes


@pytest.mark.parametrize("nome", ["", "   ", " Gabriel ", "GABRIEL"])
def test_jogador_invalido_ou_duplicado(times, nome):
    antes = deepcopy(times)
    cadastrar_jogador(times, "Minas", nome)
    assert times == antes


def test_crud_jogador_e_escopo_por_time(times):
    cadastrar_jogador(times, " cruzeiro ", " Gabriel ")
    assert buscar_jogador(times, "Cruzeiro", " GABRIEL ") is times[1]["jogadores"][0]
    editar_jogador(times, "Cruzeiro", "Gabriel", " GABRIEL ")
    editar_jogador(times, "Cruzeiro", "Gabriel", "  Theo  ")
    assert buscar_jogador(times, "Cruzeiro", "Gabriel") is None
    assert buscar_jogador(times, "Cruzeiro", "theo")["nome"] == "Theo"
    remover_jogador(times, "Cruzeiro", " THEO ")
    assert times[1]["jogadores"] == []
    assert times[0]["jogadores"] == [{"nome": "Gabriel"}]


@pytest.mark.parametrize("atual,novo", [
    ("Gabriel", ""), ("Gabriel", "   "), ("Gabriel", " theo "),
    ("Ausente", "Novo"), ("", "Novo"),
])
def test_edicao_jogador_invalida(times, atual, novo):
    cadastrar_jogador(times, "Minas", "Theo")
    antes = deepcopy(times)
    editar_jogador(times, "Minas", atual, novo)
    assert times == antes


def test_operacoes_com_time_ou_jogador_ausente(times):
    antes = deepcopy(times)
    cadastrar_jogador(times, "Ausente", "Pessoa")
    editar_jogador(times, "Ausente", "Gabriel", "Novo")
    remover_jogador(times, "Ausente", "Gabriel")
    remover_jogador(times, "Minas", "Ausente")
    remover_jogador(times, "Minas", " ")
    assert buscar_jogador(times, "Ausente", "Gabriel") is None
    assert buscar_jogador(times, "Minas", " ") is None
    assert times == antes


def test_listagens(times, capsys):
    listar_times(times)
    listar_jogadores(times, "Minas")
    listar_jogadores(times, "Cruzeiro")
    listar_jogadores(times, "Ausente")
    listar_times([])
    saida = capsys.readouterr().out
    assert "1 - Minas" in saida
    assert "1 - Gabriel" in saida
    assert "não tem jogadores" in saida
    assert "não está cadastrado" in saida
    assert "nenhum time" in saida
