# desafio_02_EditorcomDesfazer.py

pilha = []

while True:
    print("\n1 - Digitar palavra")
    print("2 - Desfazer")
    print("3 - Mostrar texto")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        palavra = input("Digite uma palavra: ")
        pilha.append(palavra)

    elif opcao == "2":
        if pilha:
            removida = pilha.pop()
            print(f"Removido: {removida}")
        else:
            print("Nada para desfazer (pilha vazia).")

    elif opcao == "3":
        print("Texto atual:", " ".join(pilha))

    elif opcao == "4":
        break

    else:
        print("Opção inválida!")



    
