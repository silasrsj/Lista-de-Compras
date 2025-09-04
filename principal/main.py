from ProjetoListaDeCompras.src.model.produto import Produto

lista_produtos: list[Produto] = []

def adicionar_produto():
    nome = input("Informe o nome do produto: ")
    unidade_de_medida = {1: "Quilograma",
                         2: "Grama",
                         3: "Litro",
                         4: "Mililitro",
                         5: "Unidade",
                         6: "Metro",
                         7: "Centímetro"}
    for chave, valor in unidade_de_medida.items():
        print(f"{chave}: {valor}")

    while True:
        try:
            escolha = int(input("Escolha a unidade de medida: "))
            if escolha in unidade_de_medida:
                break
            else:
                print("Opção inválida, tente novamente")

        except ValueError:
            input("Entrada inválida, precione ENTER para tentar novamente.")

    unidade = unidade_de_medida[escolha]

    while True:
        try:
            quantidade = int(input("Informe a quantidade do produto: "))
            break
        except ValueError:
            input("Entrada inválida, precione ENTER parar tentar novamente.")

    descricao = input("Descrição do produto: ")

    id = gerar_id()

    novo_produto = Produto(nome, unidade, quantidade, descricao)
    novo_produto.id = id
    lista_produtos.append(novo_produto)

    print("Produto adicionado com sucesso!")

def gerar_id():
    id_atual = -1
    for item in lista_produtos:
        if item.id > id_atual:
            id_atual = item.id
    return id_atual + 1

def listar_produtos(texto, lista_produtos):
    if not lista_produtos:
        print("Lista vazia, comece adicionando produtos.")
    else:
        print(texto)
        print(f"| {'ID':<3} | {'NOME':<15} | {'UNIDADE':<12} | {'QUANTIDADE':<10} | {'DESCRIÇÃO':<20}")
        for produto in lista_produtos:
            print(f"| {produto.id:<3} | {produto.nome:<15} | {produto.unidade:<12} | {produto.quantidade:<10} | {produto.descricao:<20}")

def pesquisar_produtos():
    if not lista_produtos:
        input("Lista vazia, precione ENTER para continuar.")

    else:
        lista_produtos_encontrados = []
        nome_pesquisa = input("Digite o nome do produto que deseja pesquisar: ")
        for produto in lista_produtos:
            if nome_pesquisa == produto.nome:
                lista_produtos_encontrados.append(produto)

        if not lista_produtos_encontrados:
            input(f"Nenhum produto {nome_pesquisa} encontrado, precione ENTER para continuar")

        else:
            listar_produtos("PRODUTOS ENCONTRADOS", lista_produtos_encontrados)
            input("Precione ENTER para continuar.")

def remover_produto():
    if not lista_produtos:
        input("Lista vazia, precione ENTER para continuar")
    else:
        while True:
            try:
                id_busca = int(input("Informe o ID do produto que deseja remover: "))
                if id_busca >= 0:
                    break
                else:
                    input("Erro, não contem ID negativo, precione ENTER parar tentar novamente.")

            except ValueError:
                input("Entrada inválida, precione ENTER para tentar novamente.")

        for produto in lista_produtos:
            if id_busca == produto.id:
                lista_produtos.remove(produto)
                input(f"O produto {produto.nome} de ID {produto.id} foi removido com sucesso! Precione ENTER para continuar.")
                return
            else:
                input(f"Nenhum ID [{id_busca}] encontrado, precione ENTER para continuar.")

while True:
    print("-----------------")
    print("Lista de Compras")
    print("-----------------")
    listar_produtos("PRODUTOS", lista_produtos)
    print("")
    opcoes = {
        1: "Adicionar Produto",
        2: "Pesquisar Produtos",
        3: "Remover Produto",
        4: "Sair"
    }
    for chave, valor in opcoes.items():
        print(chave, ":", valor)

    while True:
        try:
            escolha = int(input("Escolha uma das opções: "))
            break
        except ValueError:
            input("Entrada inválida, precione ENTER para tentar novamente.")

    match escolha:
        case 1:
            adicionar_produto()

        case 2:
            pesquisar_produtos()

        case 3:
            remover_produto()

        case 4:
            print("Lista de compras encerrada com sucesso!")
            break

        case _:
            input("Opção inválida, precione ENTER e tente novamente")



