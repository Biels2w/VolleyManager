import json
import os
from pathlib import Path
import tempfile

from src.times import buscar_time
from src.partidas import validar_resultado


# Guarda o campeonato na pasta data, na raiz do projeto.
CAMINHO_DADOS = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "campeonato.json"
)


def validar_nome(nome):
    return (
        isinstance(nome, str)
        and bool(nome.strip())
        and nome == nome.strip()
    )


def validar_times(times):
    if not isinstance(times, list):
        raise ValueError("A lista de times é inválida.")

    nomes_times = set()

    for time in times:
        if not isinstance(time, dict) or not validar_nome(time.get("nome")):
            raise ValueError("Existe um time com nome inválido.")

        nome = time["nome"].lower()

        if nome in nomes_times:
            raise ValueError("Existem times com nomes duplicados.")

        nomes_times.add(nome)

        jogadores = time.get("jogadores")

        if not isinstance(jogadores, list):
            raise ValueError("A lista de jogadores é inválida.")

        nomes_jogadores = set()

        for jogador in jogadores:
            if (
                not isinstance(jogador, dict)
                or not validar_nome(jogador.get("nome"))
            ):
                raise ValueError("Existe um jogador com nome inválido.")

            nome = jogador["nome"].lower()

            if nome in nomes_jogadores:
                raise ValueError(
                    "Existem jogadores duplicados no mesmo time."
                )

            nomes_jogadores.add(nome)


def reconstruir_dados(dados):
    """Valida o JSON e reconstrói os vínculos das partidas."""
    if not isinstance(dados, dict):
        raise ValueError("O campeonato deve ser um objeto JSON.")

    times = dados.get("times")
    validar_times(times)

    partidas_salvas = dados.get("partidas")

    if not isinstance(partidas_salvas, list):
        raise ValueError("A lista de partidas é inválida.")

    partidas = []
    ids = set()

    campos = {
        "id", "time_a", "time_b",
        "sets_a", "sets_b", "status"
    }

    for salva in partidas_salvas:
        if not isinstance(salva, dict) or not campos.issubset(salva):
            raise ValueError("Existe uma partida com campos ausentes.")

        identificador = salva["id"]

        if (
            type(identificador) is not int
            or identificador <= 0
            or identificador in ids
        ):
            raise ValueError(
                "Existem IDs de partidas inválidos ou duplicados."
            )

        ids.add(identificador)

        if (
            not validar_nome(salva["time_a"])
            or not validar_nome(salva["time_b"])
        ):
            raise ValueError(
                "Existe uma partida com nomes de times inválidos."
            )

        time_a = buscar_time(times, salva["time_a"])
        time_b = buscar_time(times, salva["time_b"])

        if time_a is None or time_b is None:
            raise ValueError(
                "Existem partidas vinculadas a times inexistentes."
            )

        if time_a is time_b:
            raise ValueError(
                "Um time não pode jogar contra ele mesmo."
            )

        status = salva["status"]
        sets_a = salva["sets_a"]
        sets_b = salva["sets_b"]

        if status == "pendente":
            if sets_a is not None or sets_b is not None:
                raise ValueError(
                    "Uma partida pendente não pode ter resultado."
                )

        elif status == "finalizada":
            if not validar_resultado(sets_a, sets_b):
                raise ValueError(
                    "Uma partida finalizada possui resultado inválido."
                )

        else:
            raise ValueError("Status de partida inválido.")

        # Usa os mesmos dicionários presentes na lista de times.
        partidas.append({
            "id": identificador,
            "time_a": time_a,
            "time_b": time_b,
            "sets_a": sets_a,
            "sets_b": sets_b,
            "status": status
        })

    return times, partidas


def preparar_dados(times, partidas):
    validar_times(times)

    if not isinstance(partidas, list):
        raise ValueError("A lista de partidas é inválida.")

    partidas_salvas = []

    campos = {
        "id", "time_a", "time_b",
        "sets_a", "sets_b", "status"
    }

    for partida in partidas:
        if not isinstance(partida, dict) or not campos.issubset(partida):
            raise ValueError("Existe uma partida com campos ausentes.")

        for lado in ("time_a", "time_b"):
            time = partida[lado]

            if (
                not isinstance(time, dict)
                or not validar_nome(time.get("nome"))
                or buscar_time(times, time["nome"]) is not time
            ):
                raise ValueError(
                    "A partida deve referenciar um time do cadastro."
                )

        partidas_salvas.append({
            "id": partida["id"],
            "time_a": partida["time_a"]["nome"],
            "time_b": partida["time_b"]["nome"],
            "sets_a": partida["sets_a"],
            "sets_b": partida["sets_b"],
            "status": partida["status"]
        })

    dados = {
        "times": times,
        "partidas": partidas_salvas
    }

    # Confere também IDs, status e resultados antes de gravar.
    reconstruir_dados(dados)

    return dados


def salvar_dados(times, partidas, caminho=None):
    dados = preparar_dados(times, partidas)

    destino = Path(caminho) if caminho is not None else CAMINHO_DADOS

    # Cria a pasta de destino caso ela ainda não exista.
    destino.parent.mkdir(parents=True, exist_ok=True)
    
    temporario = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=destino.parent,
            prefix=".campeonato-",
            suffix=".tmp",
            delete=False
        ) as arquivo:
            temporario = Path(arquivo.name)

            json.dump(
                dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )

            arquivo.flush()
            os.fsync(arquivo.fileno())

        # Substitui o arquivo anterior somente após concluir a escrita.
        os.replace(temporario, destino)

    finally:
        if temporario is not None and temporario.exists():
            temporario.unlink()


def carregar_dados(caminho=None):
    origem = Path(caminho) if caminho is not None else CAMINHO_DADOS

    try:
        with origem.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

    except FileNotFoundError:
        return [], []

    except (json.JSONDecodeError, UnicodeError) as erro:
        raise ValueError(
            "O arquivo de campeonato não contém JSON UTF-8 válido."
        ) from erro

    return reconstruir_dados(dados)