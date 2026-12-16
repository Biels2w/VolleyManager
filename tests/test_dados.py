import json
from copy import deepcopy

import pytest

import src.dados as dados
from src.dados import carregar_dados, salvar_dados
from src.times import editar_time, remover_time
from src.partidas import cadastrar_partida, registrar_resultado
from src.classificacao import gerar_classificacao


@pytest.fixture
def conteudo():
    return {
        "times": [{"nome": "São José", "jogadores": [{"nome": "João"}]},
                {"nome": "Minas", "jogadores": []}],
        "partidas": [{"id": 1, "time_a": "São José", "time_b": "Minas",
                    "sets_a": 3, "sets_b": 2, "status": "finalizada"}],
    }


def gravar_json(caminho, conteudo):
    caminho.write_text(json.dumps(conteudo, ensure_ascii=False), encoding="utf-8")


def test_arquivo_ausente_nao_cria_nada(tmp_path):
    caminho = tmp_path / "novo.json"
    assert carregar_dados(caminho) == ([], [])
    assert not caminho.exists()


def test_ciclo_completo_json_reconstroi_referencias(tmp_path):
    caminho = tmp_path / "campeonato.json"
    times = [{"nome": "São José", "jogadores": [{"nome": "João"}]},
            {"nome": "Minas", "jogadores": []}]
    partidas = []
    cadastrar_partida(times, partidas, "São José", "Minas")
    cadastrar_partida(times, partidas, "Minas", "São José")
    registrar_resultado(partidas, 1, 3, 2)
    esperado = gerar_classificacao(times, partidas)
    salvar_dados(times, partidas, caminho)
    assert "São José" in caminho.read_text(encoding="utf-8")
    salvos = json.loads(caminho.read_text(encoding="utf-8"))
    assert salvos["partidas"][0]["time_a"] == "São José"
    novos_times, novas_partidas = carregar_dados(caminho)
    assert gerar_classificacao(novos_times, novas_partidas) == esperado
    assert novas_partidas[0]["time_a"] is novos_times[0]
    assert novas_partidas[1]["time_b"] is novos_times[0]
    assert novos_times[0]["jogadores"] == [{"nome": "João"}]
    editar_time(novos_times, "São José", "São José Vôlei")
    remover_time(novos_times, "São José Vôlei", novas_partidas)
    assert len(novos_times) == 2
    salvar_dados(novos_times, novas_partidas, caminho)
    assert carregar_dados(caminho)[1][0]["time_a"]["nome"] == "São José Vôlei"


def test_json_legado_sem_versao_e_caminho_padrao_estavel(tmp_path, monkeypatch, conteudo):
    caminho = tmp_path / "campeonato.json"
    gravar_json(caminho, conteudo)
    monkeypatch.setattr(dados, "CAMINHO_DADOS", caminho)
    outra_pasta = tmp_path / "outra"
    outra_pasta.mkdir()
    monkeypatch.chdir(outra_pasta)
    times, partidas = carregar_dados()
    salvar_dados(times, partidas)
    assert caminho.exists()
    assert not (outra_pasta / "campeonato.json").exists()


@pytest.mark.parametrize("conteudo", [None, [], {}, {"times": []},
    {"times": None, "partidas": []}, {"times": [], "partidas": {}},
    {"times": [None], "partidas": []},
    {"times": [{"nome": "Time"}], "partidas": []},
    {"times": [{"nome": "Time", "jogadores": None}], "partidas": []},
])
def test_estrutura_invalida_preserva_arquivo(tmp_path, conteudo):
    caminho = tmp_path / "campeonato.json"
    gravar_json(caminho, conteudo)
    antes = caminho.read_bytes()
    with pytest.raises(ValueError):
        carregar_dados(caminho)
    assert caminho.read_bytes() == antes


@pytest.mark.parametrize("nome", [None, 1, True, "", "  ", " Minas "])
def test_nome_time_invalido(tmp_path, conteudo, nome):
    conteudo["times"][0]["nome"] = nome
    caminho = tmp_path / "campeonato.json"
    gravar_json(caminho, conteudo)
    with pytest.raises(ValueError, match="nome inválido"):
        carregar_dados(caminho)


@pytest.mark.parametrize("jogadores", [[{}], [None], [{"nome": ""}], [{"nome": 12}],
    [{"nome": "João"}, {"nome": "joão"}]])
def test_jogadores_invalidos(tmp_path, conteudo, jogadores):
    conteudo["times"][0]["jogadores"] = jogadores
    caminho = tmp_path / "campeonato.json"
    gravar_json(caminho, conteudo)
    with pytest.raises(ValueError):
        carregar_dados(caminho)


def test_times_duplicados(tmp_path, conteudo):
    conteudo["times"].append({"nome": "minas", "jogadores": []})
    caminho = tmp_path / "campeonato.json"
    gravar_json(caminho, conteudo)
    with pytest.raises(ValueError, match="times com nomes duplicados"):
        carregar_dados(caminho)


@pytest.mark.parametrize("campo,valor", [
    ("id", 0), ("id", -1), ("id", True), ("id", 1.0), ("id", "1"),
    ("time_a", "Ausente"), ("time_a", None), ("time_b", "São José"),
    ("sets_a", 2), ("sets_a", 3.0), ("sets_b", True),
    ("status", "desconhecido"), ("status", "pendente"),
])
def test_partidas_invalidas(tmp_path, conteudo, campo, valor):
    conteudo["partidas"][0][campo] = valor
    caminho = tmp_path / "campeonato.json"
    gravar_json(caminho, conteudo)
    with pytest.raises(ValueError):
        carregar_dados(caminho)


@pytest.mark.parametrize("partida", [None, {}, {"id": 1}])
def test_partida_com_campos_ausentes(tmp_path, conteudo, partida):
    conteudo["partidas"] = [partida]
    caminho = tmp_path / "campeonato.json"
    gravar_json(caminho, conteudo)
    with pytest.raises(ValueError, match="campos ausentes"):
        carregar_dados(caminho)


def test_id_duplicado(tmp_path, conteudo):
    conteudo["partidas"].append(deepcopy(conteudo["partidas"][0]))
    caminho = tmp_path / "campeonato.json"
    gravar_json(caminho, conteudo)
    with pytest.raises(ValueError, match="IDs"):
        carregar_dados(caminho)


@pytest.mark.parametrize("bytes_invalidos", [b"", b"{", b"null trailing", b"\xff\xfe"])
def test_json_truncado_ou_codificacao_invalida(tmp_path, bytes_invalidos):
    caminho = tmp_path / "campeonato.json"
    caminho.write_bytes(bytes_invalidos)
    with pytest.raises(ValueError, match="JSON UTF-8 válido"):
        carregar_dados(caminho)
    assert caminho.read_bytes() == bytes_invalidos


def test_salvar_lista_vazia(tmp_path):
    caminho = tmp_path / "campeonato.json"
    salvar_dados([], [], caminho)
    assert carregar_dados(caminho) == ([], [])


@pytest.mark.parametrize("ponto_falha", ["replace", "fsync", "dump"])
def test_falha_gravacao_preserva_arquivo_e_remove_temporario(tmp_path, monkeypatch, ponto_falha):
    caminho = tmp_path / "campeonato.json"
    salvar_dados([], [], caminho)
    antes = caminho.read_bytes()

    def falhar(*args, **kwargs):
        raise OSError("Falha de disco simulada")

    if ponto_falha == "dump":
        monkeypatch.setattr(dados.json, "dump", falhar)
    else:
        monkeypatch.setattr(dados.os, ponto_falha, falhar)
    with pytest.raises(OSError, match="Falha de disco"):
        salvar_dados([{"nome": "Minas", "jogadores": []}], [], caminho)
    assert caminho.read_bytes() == antes
    assert list(tmp_path.iterdir()) == [caminho]


def test_falha_de_leitura_nao_e_tratada_como_campeonato_vazio(tmp_path, monkeypatch):
    def falhar(*args, **kwargs):
        raise PermissionError("Sem permissão")
    monkeypatch.setattr(dados.Path, "open", falhar)
    with pytest.raises(PermissionError):
        carregar_dados(tmp_path / "campeonato.json")


def test_nao_salvar_referencia_fora_do_cadastro(tmp_path, conteudo):
    caminho = tmp_path / "campeonato.json"
    gravar_json(caminho, conteudo)
    times, partidas = carregar_dados(caminho)
    antes = caminho.read_bytes()
    partidas[0]["time_a"] = deepcopy(times[0])
    with pytest.raises(ValueError, match="referenciar um time do cadastro"):
        salvar_dados(times, partidas, caminho)
    assert caminho.read_bytes() == antes


def test_nao_salvar_placar_invalido(tmp_path, conteudo):
    caminho = tmp_path / "campeonato.json"
    gravar_json(caminho, conteudo)
    times, partidas = carregar_dados(caminho)
    antes = caminho.read_bytes()
    partidas[0]["sets_b"] = 3
    with pytest.raises(ValueError):
        salvar_dados(times, partidas, caminho)
    assert caminho.read_bytes() == antes
