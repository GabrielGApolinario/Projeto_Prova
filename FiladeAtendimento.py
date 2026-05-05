# desafio_03_FiladeAtendimento.py

fila = []

while True:
    print("\n1 - Adicionar aluno")
    print("2 - Atender aluno")
    print("3 - Mostrar fila")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do aluno: ")
        fila.append(nome)

    elif opcao == "2":
        if fila:
            atendido = fila.pop(0)
            print(f"Atendendo: {atendido}")
        else:
            print("Fila vazia!")

    elif opcao == "3":
        print("Fila atual:", " -> ".join(fila))

    elif opcao == "4":
        break

    else:
        print("Opção inválida!")