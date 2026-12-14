from times import cadastrar_time, listar_times, buscar_time, remover_time, editar_time
from jogadores import cadastrar_jogador, listar_jogadores, buscar_jogador, remover_jogador, editar_jogador

times = []
partidas = []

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

        time_encontrado = buscar_time(times, nome)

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

    
    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
