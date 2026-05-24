import os

contas = {}
produtos = {}

line = '='*50

def limpar():
    os.system('cls')

def menu_principal():
    while True:
        limpar()
        print(line)
        print('🏠 Faça Login 🏠'.center(50))
        print(line)

        print('1 - Criar conta 🛠️', '\n2 - Login 🏠', '\n3 - Logout 🏃')
        print(line)

        escolha = input('Escolha uma opção: ')

        if escolha == '1':
            criar_conta()
        elif escolha == '2':
            login()
        elif escolha == '3':
            print(line)
            print('Bye Bye 👋')
            print(line)
            input('saindo...')
            break
        else:
            print(line)
            print('Escolha invalida ❌')
            print(line)
            input('voltando...')
            

# Sistema de criar contas
    # Criar conta
def criar_conta():
     while True:
        limpar()
        print(line)
        print('🛠️ Crie sua conta 🛠️'.center(50))
        print(line)

        nome = input('Digite seu nome: ').strip()

        if nome == '':
            print(line)
            print('O nome não pode ficar vazio ❌')
            print(line)

            input('voltando...')
            return
        
        if nome in contas:
            print(line)
            print('Essa conta já existe ❌')
            print(line)

            input('voltando...')
            return

        senha = input('Crie uma senha: ').strip()

        if senha == '':
            print(line)
            print('A senha não pode ficar vazia ❌')
            print(line)

            input('voltando...')
            return

        print(line)
        acesso = input('Deseja acesso de adm? (y/n): ')
        
        if acesso == 'y':
            contas[nome] = {
                "senha": senha,
                "cargo": "admin"
                }
        elif acesso == 'n':
             contas[nome] = {
                "senha": senha,
                "cargo": "cliente"
                }
        else:
            print(line)
            print('Responda apenas com (y/n) ❌')
            print(line)

            input('voltando...')
            return
        
        print(line)
        print('Conta criada com sucesso ✅')
        print(line)

        input('voltando...')
        return


    # Login
def login():
    while True:
        limpar()
        print(line)
        print('🏠 Faça login 🏠'.center(50))
        print(line)

        nome = input('Digite seu nome: ')

        if nome in contas:
            print(line)
            print(f'Olá, {nome} !')
            print(line)
        else:
            print(line)
            print('Conta não encontrada ❌')
            print(line)

            input('voltando...')
            return
        
        senha = input('Digite sua senha: ')

        if contas[nome]["senha"] == senha:
            print(line)
            print('Login feito com sucesso ✅')
            print(line)

            input('entrando...')

        else:
            print(line)
            print('Senha incorreta ❌')
            print(line)

            input('voltando...')
            return
            
        
        if contas[nome]["cargo"] == "admin":
            menu_adm()
        elif contas[nome]["cargo"] == "cliente":
            menu_cliente()






# Ao logar se o user for adm ele pode
def menu_adm():
     while True:
        limpar()
        print(line)
        print('🛡️  Menu de Adimistração🛡️'.center(50))
        print(line)

        print('1 - Cadastrar produto ✍️', '\n2 - Ver produtos 👀', '\n3 - Editar produto 🛠️', '\n4 - Remover produto ❌', '\n5 - Buscar produto 🔍', '\n6 - Entrada de estoque ➡️', '\n7 - Saída de estoque ⬅️', '\n8 - Logout 🏃')
        print(line)

        escolha = input('Escolha uma opção: ')

        if escolha == '1':
            cadadtrar_produto()
        elif escolha == '2':
            ver_produtos()
        elif escolha == '3':
            edit_produto()
        elif escolha == '4':
            remover_menu()
        elif escolha == '5':
            buscar_produto()
        elif escolha == '6':
            entrada_estoque()
        elif escolha == '7':
            saida_estoque()
        elif escolha == '8':
            print(line)
            print('Bye Bye 👋')
            print(line)

            input('voltando...')
            menu_principal()
        else:
            print(line)
            print('Escolha invalida ❌')
            print(line)
            input('voltando...')
        
    # cadastrar produtos
def cadadtrar_produto():
        limpar()
        print(line)
        print('✍️  Cadastre um novo produto✍️'.center(50))
        print(line)

        nome = input('Digite o nome do produto: ').strip()

        if nome == '':
            print(line)
            print('O nome não pode ficar vazio ❌')
            print(line)

            input('voltando...')
            return
        
        if nome in produtos:
            print(line)
            print('Essa produto já está cadastrado ❌')
            print(line)

            input('voltando...')
            return
        try:
            preco = float(input('Digite o preço do produto: ').replace(',','.'))
        except ValueError:
            print(line)
            print('Digite apenas numeros ❌')
            print(line)

            input('voltando...')
            return
        try:
            qtd = float(input('Digite a quantidade desse produto: '))
        except ValueError:
            print(line)
            print('Digite apenas numeros ❌')
            print(line)

            input('voltando...')
            return
        
        produtos[nome] = {
            "preco": preco,
            "qtd": qtd
            }      
            
        print(line)

        print(
            f'{nome} | '
            f'R${preco:.2f}'.replace('.', ',') +
            f' | Estoque: {qtd}'
        )

        print(line)
        input('voltando...')
        return
        
# Ver todos os produtos
def ver_produtos():
        limpar()
        print(line)
        print('📚  Todos os produtos 📚'.center(50))
        print(line)

        if len(produtos) == 0:
            print('Nenhum produto cadastrado ❌')
            print(line)

            input('voltando...')
            return

        for indice, (nome, info) in enumerate(produtos.items(),start=1):
            print(
            f'{indice} - {nome} | '
            f'R${info["preco"]:.2f} | '
            f'Estoque: {info["qtd"]}'
         )
        print(line)
        input('voltando...')
        return


        

    # editar produtos
def edit_produto():
    limpar()
    print(line)
    print('🛠️ Editar produtos 🛠️'.center(50))
    print(line)

    if len(produtos) == 0:
        print('Nenhum produto cadastrado ❌')
        print(line)

        input('voltando...')
        return

    for indice, (nome, info) in enumerate(produtos.items(), start=1):
        print(
            f'{indice} - {nome} | '
            f'R${info["preco"]:.2f} | '
            f'Estoque: {info["qtd"]}'
        )

    print(line)

    try:
        edit = int(input('Digite o número do produto: '))

        if edit < 1 or edit > len(produtos):
            print(line)
            print('Produto inválido ❌')
            print(line)

            input('voltando...')
            return

        lista_produtos = list(produtos.items())

        nome_antigo, info_antiga = lista_produtos[edit - 1]

        print(line)

        novo_nome = input('Digite o novo nome: ').strip()

        if novo_nome == '':
            print(line)
            print('O nome não pode ficar vazio ❌')
            print(line)

            input('voltando...')
            return

        try:
            novo_preco = float(
                input('Digite o novo preço: ').replace(',', '.')
            )

        except ValueError:
            print(line)
            print('Digite apenas números no preço ❌')
            print(line)

            input('voltando...')
            return

        try:
            nova_qtd = int(
                input('Digite o novo estoque: ')
            )

        except ValueError:
            print(line)
            print('Digite apenas números no estoque ❌')
            print(line)

            input('voltando...')
            return

        del produtos[nome_antigo]

        produtos[novo_nome] = {
            "preco": novo_preco,
            "qtd": nova_qtd
        }

        print(line)

        print(
            f'{novo_nome} | '
            f'R${novo_preco:.2f}'.replace('.', ',') +
            f' | Estoque: {nova_qtd}'
        )

        print('Produto editado com sucesso ✅')
        print(line)

        input('voltando...')

    except ValueError:
        print(line)
        print('Digite apenas números ❌')
        print(line)

        input('voltando...')


            
    except:
            
            print(line)
            print('Digite apenas números ❌')
            print(line)

            input('voltando...')
            return
            



    # remover produtos
def remover_menu():
        limpar()
        print(line)
        print('❌  Remover produtos ❌'.center(50))
        print(line)

        print('1 - Remover 1 produto ❌', '\n2 - Remover todos os produtos 🗑️', '\n3 - Sair 🏃')
        print(line)

        opcao = input('Escolha uma opção: ')
        print(line)

        if opcao == '1':
            remover_produtos()
        elif opcao == '2':
            produtos.clear()
            print('produtos removidos ✅')
            print(line)

            input('voltando...')
            return



        elif opcao == '3':
            return
        else:
            print('Opção invalida ❌')
            print(line)

            input('voltando...')
            return
def remover_produtos():
    limpar()
    print(line)
    print('🛠️ Editar produtos 🛠️'.center(50))
    print(line)

    if len(produtos) == 0:
        print('Nenhum produto cadastrado ❌')
        print(line)

        input('voltando...')
        return

    for indice, (nome, info) in enumerate(produtos.items(), start=1):
        print(
            f'{indice} - {nome} | '
            f'R${info["preco"]:.2f} | '
            f'Estoque: {info["qtd"]}'
        )

    print(line)

    try:
        remover = int(input('Digite o número do produto: '))

        if remover < 1 or remover > len(produtos):
            print(line)
            print('Produto inválido ❌')
            print(line)

            input('voltando...')
            return
        
        lista_produtos = list(produtos.items())

        nome_produto, info = lista_produtos[remover - 1]

        del produtos[nome_produto]

        print(line)
        print('Produto apagado com sucesso ✅')
        input()
        return
    except ValueError:
        print(line)
        print('Digite apenas números ❌')
        print(line)

        input('voltando...')



    
    
    
    # adicionar estoque

    # remover estoque

    # ver todos os produtos
def buscar_produto():
        limpar()

        print(line)
        print('🔍 Buscar produto 🔍'.center(50))
        print(line)

        busca = input('Digite o nome do produto: ').strip().lower()

        print(line)

        encontrado = False

        for nome, info in produtos.items():

            if busca in nome.lower():

                print(
                    f'{nome} | '
                    f'R${info["preco"]:.2f} | '
                    f'Estoque: {info["qtd"]}'
                )

                encontrado = True

        if encontrado == False:
            print('Produto não encontrado ❌')

        print(line)

        input('voltando...')
def entrada_estoque():
    limpar()

    print(line)
    print('➡️ Entrada de estoque ➡️'.center(50))
    print(line)

    if len(produtos) == 0:
        print('Nenhum produto cadastrado ❌')
        print(line)

        input('voltando...')
        return

    for indice, (nome, info) in enumerate(produtos.items(), start=1):

        print(
            f'{indice} - {nome} | '
            f'R${info["preco"]:.2f} | '
            f'Estoque: {info["qtd"]}'
        )

    print(line)

    try:
        escolha = int(input('Escolha o produto: '))

        if escolha < 1 or escolha > len(produtos):
            print(line)
            print('Produto inválido ❌')
            print(line)

            input('voltando...')
            return

        lista_produtos = list(produtos.items())

        nome_produto, info = lista_produtos[escolha - 1]

        adicionar = int(input('Quantidade para adicionar: '))

        if adicionar <= 0:
            print(line)
            print('Digite uma quantidade válida ❌')
            print(line)

            input('voltando...')
            return

        produtos[nome_produto]["qtd"] += adicionar

        print(line)
        print('Estoque atualizado ✅')
        print(line)

        input('voltando...')

    except ValueError:
        print(line)
        print('Digite apenas números ❌')
        print(line)

        input('voltando...')
def saida_estoque():
    limpar()

    print(line)
    print('⬅️ Saída de estoque ⬅️'.center(50))
    print(line)

    if len(produtos) == 0:
        print('Nenhum produto cadastrado ❌')
        print(line)

        input('voltando...')
        return

    for indice, (nome, info) in enumerate(produtos.items(), start=1):

        print(
            f'{indice} - {nome} | '
            f'R${info["preco"]:.2f} | '
            f'Estoque: {info["qtd"]}'
        )

    print(line)

    try:
        escolha = int(input('Escolha o produto: '))

        if escolha < 1 or escolha > len(produtos):
            print(line)
            print('Produto inválido ❌')
            print(line)

            input('voltando...')
            return

        lista_produtos = list(produtos.items())

        nome_produto, info = lista_produtos[escolha - 1]

        remover = int(input('Quantidade para remover: '))

        if remover <= 0:
            print(line)
            print('Digite uma quantidade válida ❌')
            print(line)

            input('voltando...')
            return

        if remover > produtos[nome_produto]["qtd"]:
            print(line)
            print('Estoque insuficiente ❌')
            print(line)

            input('voltando...')
            return

        produtos[nome_produto]["qtd"] -= remover

        print(line)
        print('Estoque atualizado ✅')
        print(line)

        input('voltando...')

    except ValueError:
        print(line)
        print('Digite apenas números ❌')
        print(line)

        input('voltando...')
# User comun pode
def menu_cliente():

    while True:

        limpar()

        print(line)
        print('🛒 Menu do Cliente 🛒'.center(50))
        print(line)

        print(
            '1 - Ver produtos 👀',
            '\n2 - Buscar produto 🔍',
            '\n3 - Logout 🏃'
        )

        print(line)

        escolha = input('Escolha uma opção: ')

        if escolha == '1':
            ver_produtos()

        elif escolha == '2':
            buscar_produto()

        elif escolha == '3':

            print(line)
            print('Logout realizado ✅')
            print(line)

            input('voltando...')
            menu_principal()

        else:
            print(line)
            print('Opção inválida ❌')
            print(line)

            input('voltando...')
    # visualizar produtos
    # buscar produtos
menu_principal()