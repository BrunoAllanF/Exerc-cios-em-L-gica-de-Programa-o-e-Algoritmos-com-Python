# Mensagem de boas-vindas
print("Bem vindo à Empresa do Bruno Allan")
print("-" * 55)

# Lista de funcionários
lista_funcionarios = []

# Id global RU
id_global = 5180837

# Função para cadastrar funcionário
def cadastrar_funcionario(id):
    print("\n---------------- MENU CADASTRAR FUNCIONÁRIO ----------------")
    print(f"Id do Funcionário: {id}")
    funcionario = {}
    funcionario['id'] = id
    funcionario['nome'] = input("Por favor entre com o nome do Funcionário: ")
    funcionario['setor'] = input("Por favor entre com o setor do Funcionário: ")
    funcionario['salario'] = float(input("Por favor entre com o salário do Funcionário: "))
    lista_funcionarios.append(funcionario.copy())
    print("-" * 60)

# Função para consultar funcionários
def consultar_funcionarios():
    while True:
        print("\n---------------- MENU CONSULTAR FUNCIONÁRIO ----------------")
        print("Escolha a opção desejada:")
        print("1 - Consultar Todos os Funcionários")
        print("2 - Consultar Funcionário por id")
        print("3 - Consultar Funcionário(s) por setor")
        print("4 - Retornar")
        opcao = input(">> ")

        if opcao == "1":
            for func in lista_funcionarios:
                print("-" * 29)
                print(f"id: {func['id']}")
                print(f"nome: {func['nome']}")
                print(f"setor: {func['setor']}")
                print(f"salário: {func['salario']}")
                print("-" * 29)
        elif opcao == "2":
            id_pesquisa = int(input("Digite o id do funcionário: "))
            encontrado = False
            for func in lista_funcionarios:
                if func['id'] == id_pesquisa:
                    print("-" * 29)
                    print(f"id: {func['id']}")
                    print(f"nome: {func['nome']}")
                    print(f"setor: {func['setor']}")
                    print(f"salário: {func['salario']}")
                    print("-" * 29)
                    encontrado = True
            if not encontrado:
                print("Id não encontrado.")
        elif opcao == "3":
            setor_pesquisa = input("Digite o setor do(s) funcionário(s): ")
            encontrados = [func for func in lista_funcionarios if func['setor'].lower() == setor_pesquisa.lower()]
            if encontrados:
                for func in encontrados:
                    print("-" * 29)
                    print(f"id: {func['id']}")
                    print(f"nome: {func['nome']}")
                    print(f"setor: {func['setor']}")
                    print(f"salário: {func['salario']}")
                    print("-" * 29)
            else:
                print("Nenhum funcionário encontrado neste setor.")
        elif opcao == "4":
            break
        else:
            print("Opção inválida. Tente novamente.")

# Função para remover funcionário
def remover_funcionario():
    print("\n---------------- MENU REMOVER FUNCIONÁRIO ----------------")
    while True:
        id_remover = int(input("Digite o id do funcionário a ser removido: "))
        for func in lista_funcionarios:
            if func['id'] == id_remover:
                lista_funcionarios.remove(func)
                print("Funcionário removido com sucesso!")
                print("-" * 60)
                return
        print("Id inválido. Tente novamente.")

# Menu principal
while True:
    print("\n---------------- MENU PRINCIPAL ----------------")
    print("Escolha a opção desejada:")
    print("1 - Cadastrar Funcionários")
    print("2 - Consultar Funcionário(s)")
    print("3 - Remover Funcionário")
    print("4 - Sair")
    escolha = input(">> ")

    if escolha == "1":
        cadastrar_funcionario(id_global)
        id_global += 1
    elif escolha == "2":
        consultar_funcionarios()
    elif escolha == "3":
        remover_funcionario()
    elif escolha == "4":
        print("Encerrando o programa. Até logo!")
        break
    else:
        print("Opção inválida. Tente novamente.")
        