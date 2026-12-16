from times import cadastrar_time, listar_times, buscar_time, remover_time, editar_time
from jogadores import cadastrar_jogador, listar_jogadores, buscar_jogador, remover_jogador, editar_jogador
from partidas import cadastrar_partida, listar_partidas, buscar_partida, remover_partida, registrar_resultado
from classificacao import exibir_classificacao
from estatisticas import exibir_estatisticas
from dados import salvar_dados, carregar_dados

def salvar_com_seguranca(times, partidas):
    try:
        salvar_dados(times, partidas)

    except (OSError, ValueError) as erro:
        print(f"Não foi possível salvar: {erro}")
        print(
            "As alterações continuam na memória. "
            "Corrija o problema e tente sair novamente."
        )
        return False

    print("Dados salvos com sucesso!")
    return True


def executar_menu():
    try:
        times, partidas = carregar_dados()

    except (OSError, ValueError) as erro:
        print(f"Não foi possível carregar o campeonato: {erro}")
        print(
            "O arquivo foi preservado. Corrija-o ou restaure "
            "uma cópia antes de abrir novamente."
        )
        return

    try:
        executar_opcoes(times, partidas)

    except (EOFError, KeyboardInterrupt):
        print("\nEntrada encerrada. Salvando os dados antes de sair...")

        if not salvar_com_seguranca(times, partidas):
            print("Encerrado sem salvar as alterações pendentes.")

def executar_opcoes(times, partidas):

    while True:

        print("\n===== VOLLEYMANAGER =====")
        print("1 - Cadastrar time")
        print("2 - Listar times")
        print("3 - Buscar times")
        print("4 - Remover time")
        print("5 - Cadastrar jogador")
        print("6 - Listar jogadores")
        print("7 - Buscar jogador")
        print("8 - Remover jogador")
        print("9 - Editar time")
        print("10 - Editar jogador")
        print("11 - Cadastrar partida")
        print("12 - Listar partidas")
        print("13 - Buscar partida")
        print("14 - Remover partida")
        print("15 - Registrar resultado")
        print("16 - Classificação do campeonato")
        print("17 - Estatísticas de um time")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar = input("Digite o nome do time que deseja cadastrar: ")
            cadastrar_time(times, cadastrar)

        elif opcao == "2":
            listar_times(times)

        elif opcao == "3":
            buscar = input("Digite o nome do time que deseja encontrar: ")
            time_encontrado = buscar_time(times, buscar)

            if time_encontrado:
                print(f"Time encontrado! O time '{time_encontrado['nome']}' está cadastrado.")
            else:
                print(f"Time não encontrado! O time '{buscar}' não está cadastrado.")
        
        elif opcao == "4":
            nome = input("Digite o nome do time que deseja remover: ")

            remover_time(times, nome, partidas)

            if not time_encontrado:
                print("Time não encontrado.")

            else:
                possui_partida = False

                for partida in partidas:

                    if (
                        partida["time_a"] is time_encontrado
                        or partida["time_b"] is time_encontrado
                    ):
                        possui_partida = True
                        break

                if possui_partida:
                    print("O time possui partidas cadastradas.")
                else:
                    remover_time(times, nome)

        elif opcao == "5":
            time_desejado = input("Em qual time deseja cadastrar o jogador: ")

            if buscar_time(times, time_desejado):
                nome_jogador = input("Digite o nome do jogador que deseja cadastrar: ")
                cadastrar_jogador(times, time_desejado, nome_jogador)
            else:
                print(f"O time '{time_desejado}' não está cadastrado")

        elif opcao == "6":
            if not times:
                print("Não existe nenhum time cadastrado")
            else:
                print("Times cadastrados:")
                listar_times(times)
                time_desejado = input("De qual time você deseja listar os jogadores: ")

                if buscar_time(times, time_desejado):
                    listar_jogadores(times, time_desejado)
                else:
                    print(f"O time '{time_desejado}' não está cadastrado")

        elif opcao == "7":

            nome_time = input("Digite o nome do time: ")

            if not buscar_time(times, nome_time):
                print("Time não encontrado.")
            else:
                nome_jogador = input("Digite o nome do jogador: ")

                jogador = buscar_jogador(
                    times, nome_time, nome_jogador)
                
                if jogador:
                    print(f"Jogador encontrado: {jogador['nome']}")
                else:
                    print("Jogador não encontrado.")


        elif opcao == "8":
            nome_time = input("Digite o nome do time: ")
            nome_jogador = input("Digite o nome do jogador: ")

            remover_jogador(times, nome_time, nome_jogador)

        elif opcao == "9":

            nome_atual = input("Nome atual do time: ")
            novo_nome = input("Novo nome do time: ")

            editar_time(times, nome_atual, novo_nome)


        elif opcao == "10":

            nome_time = input("Nome do time: ")
            nome_atual = input("Nome atual do jogador: ")
            novo_nome = input("Novo nome do jogador: ")

            editar_jogador(
                times, nome_time, nome_atual, novo_nome
            )

        elif opcao == "11":

            nome_a = input("Nome do primeiro time: ")
            nome_b = input("Nome do segundo time: ")

            cadastrar_partida(times, partidas, nome_a, nome_b)


        elif opcao == "12":

            listar_partidas(partidas)


        elif opcao == "13":

            try:
                id_partida = int(input("ID da partida: "))

                partida = buscar_partida(partidas, id_partida)

                if partida:
                    listar_partidas([partida])
                else:
                    print("Partida não encontrada.")

            except ValueError:
                print("Digite um ID válido.")

        elif opcao == "14":

            try:
                id_partida = int(input("ID da partida: "))

                remover_partida(partidas, id_partida)

            except ValueError:
                print("Digite um ID válido.")


        elif opcao == "15":

            try:
                id_partida = int(input("ID da partida: "))

                sets_a = int(input("Sets do primeiro time: "))
                sets_b = int(input("Sets do segundo time: "))

                registrar_resultado(
                    partidas, id_partida, sets_a, sets_b
                )

            except ValueError:
                print("Digite apenas números inteiros.")

        elif opcao == "16":
            exibir_classificacao(times, partidas)

        elif opcao == "17":
            nome_time = input("Digite o nome do time: ")
            exibir_estatisticas(times, partidas, nome_time)

        
        elif opcao == "0":
            if salvar_com_seguranca(times, partidas):
                print("Saindo...")
                break
        
        else:
            print("Opção inválida!")

        # Salva após as opções que podem alterar os dados.
        if opcao in {"1", "4", "5", "8", "9", "10", "11", "14", "15"}:
            salvar_com_seguranca(times, partidas)
