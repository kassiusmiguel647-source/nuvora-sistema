print("--- BEM-VINDO AO SISTEMA NUVORA ---")

while True:
    # 1. O MENU DE OPÇÕES
    print("\nO que você deseja fazer?")
    print("1 - Cadastrar novo produto")
    print("2 - Ver estoque atual")
    print("3 - Sair do sistema")
    
    opcao = input("Digite o número da opção: ")

    # 2. A ESCOLHA DO USUÁRIO
    if opcao == "1":
        nome_produto = input("Digite o nome do produto: ")
        preco = input("Digite o preço do produto: ")
        
        arquivo = open("estoque.txt", "a")
        arquivo.write("Produto: " + nome_produto + " | Preço: R$ " + preco + "\n")
        arquivo.close()
        print("-> Produto salvo com sucesso!")

    elif opcao == "2":
        print("\n--- PRODUTOS NO ESTOQUE ---")
        arquivo = open("estoque.txt", "r") # O "r" significa "read" (ler)
        for linha in arquivo: # Para cada linha dentro do arquivo...
            print(linha.strip()) # ...mostre a linha (o .strip() tira aquele "Enter" invisível do final)
        arquivo.close()
        print("---------------------------")

    elif opcao == "3":
        print("Fechando o sistema Nuvora... Até logo!")
        break # Quebra o loop e fecha o programa

    else:
        print("Opção inválida! Digite 1, 2 ou 3.")