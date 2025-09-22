"""
Desenvolvido por: Lucas Alvarenga
Curso: Big Data e Inteligência Analítica

"""



def menu_principal():
    print(f"\n{7 * '#'} MENU PRINCIPAL {7 * '#'}")
    print("(1) Gerenciar estudantes.\n(2) Gerenciar disciplinas.\n(3) Gerenciar professores.\n(4) Gerenciar turmas.\n(5) Gerenciar matriculas.\n(9) Sair.")

    try: #Usuario deve digitar um valor inteiro, caso contrario será informado erro e solicitado para digitar novamente uma opção válida
        escolha = int(input("\ninforme a opção desejada: "))
        return escolha #retornando a escolha do usuario  na função
    except:
        print("\nOpção invalida! Digite novamente..\n")
        return menu_principal()

lista_nome = [] #definindo a lista no ambiente global para que possa ser acessada


def menu_operacoes():
    try: #tratamento de erro, caso o usuario não digite um valor inteiro
        print("\n1. Incluir\n2. Listar\n3. Atualizar\n4. Excluir\n5. Voltar ao menu principal\n") #opções do menu de operações
        opcao_usuario = int(input("informe a ação desejada: "))

        if opcao_usuario == 1: #opção para incluir
            print(f"\n{4 * "-"} INCLUIR {4 * "-"}\n")
            nome = input("Digite o nome: ")
            lista_nome.append(nome)
        elif opcao_usuario ==  2:
            print(f"\n{4 * "-"} LISTAR {4 * "-"}\n")
            for i in lista_nome: #percorre os itens da lista e armazena na variavel i
                if len(lista_nome) == 0:
                    print("\nNão há estudantes cadastrados\n")
                else:
                    print(f"\n{i}\n")


            input("\nPressione Enter para continuar\n")
        elif opcao_usuario == 3:
            print(f"\n{4 * "-"} EM DESENVOLVIMENTO.. {4 * "-"}\n")
            menu_principal()
        elif opcao_usuario == 4:
            print(f"\n{4 * "-"} EM DESENVOLVIMENTO.. {4 * "-"}\n")
            menu_principal()
        elif opcao_usuario == 5:
            print(f"\n{4 * "-"} Voltar ao menu de principal {4 * "-"}\n")
            menu_principal()
        else:
            print("\nFavor digitar uma opção entre 1 a 5\n")
        return opcao_usuario # return irá mostrar a opção que o usuario escolheu
    except ValueError:
        print("\nFavor escolher opção válida\n")
        return menu_operacoes()



while True:

    opcao_escolhida = menu_principal() # variavel recebendo a função, que automaticamente chama o input da função
    if opcao_escolhida >= 1 and opcao_escolhida <= 5 or opcao_escolhida == 9: #verifica as opções do menu principal escolhida pelo usuario
        if opcao_escolhida == 1:
            print(f"\n{7 * '*'}[ESTUDANTES] MENU DE OPERAÇOES {7 * '*'}\n")
            while menu_operacoes() == 1 or menu_operacoes() <=2: #enquanto a opção do usuario for Incluir e Listar, ficará dentro do lopping e retornará a opção do menu de operações
                menu_operacoes()
        elif opcao_escolhida == 2:
            print(f"\n{7 * '*'}EM DESENVOLVIMENTO.{7 * '*'}\n")
        elif opcao_escolhida == 3:
            print(f"\n{7 * '*'}EM DESENVOLVIMENTO..{7 * '*'}\n")
        elif opcao_escolhida == 4:
            print(f"\n{7 * '*'}EM DESENVOLVIMENTO..{7 * '*'}\n")
        elif opcao_escolhida == 5:
            print(f"\n{7 * '*'}EM DESENVOLVIMENTO..{7 * '*'}\n")
        elif opcao_escolhida == 9:
            print("\nFim do programa")
            break # se opção escolhida for igual a 9, sairá do lopping infinito
        else:
            print("Opção invalida") #se o usuario não digitar uma opção entre os if elif, irá mostrar essa mensagem e chamará o lopping novamente"""


