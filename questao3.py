# Mensagem de boas-vindas formatada como no exemplo
print("=" * 50)
print("Bem-vindo à Fábrica de Camisetas do Bruno Allan Ferreira e Silva!")
print("=" * 50)

# Função para escolher o modelo
def escolha_modelo():
    while True:
        print("\nEntre com o modelo desejado:")
        print("MCS - Manga Curta Simples")
        print("MLS - Manga Longa Simples")
        print("MCE - Manga Curta Com Estampa")
        print("MLE - Manga Longa Com Estampa")
        modelo = input(">>").strip().upper()

        if modelo == "MCS":
            return "MCS", 1.80
        elif modelo == "MLS":
            return "MLS", 2.10
        elif modelo == "MCE":
            return "MCE", 2.90
        elif modelo == "MLE":
            return "MLE", 3.20
        else:
            print("Escolha inválida, entre com o modelo novamente.")

# Função para número de camisetas
def num_camisetas():
    while True:
        try:
            quantidade = int(input("\nEntre com o número de camisetas: "))
            if quantidade > 20000:
                print("Não aceitamos tantas camisetas de uma vez.")
                print("Por favor, entre com o número de camisetas novamente.")
                continue
            if quantidade < 20:
                desconto = 0
            elif quantidade < 200:
                desconto = 0.05
            elif quantidade < 2000:
                desconto = 0.07
            else:
                desconto = 0.12
            return quantidade, desconto
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")

# Função para o frete
def frete():
    while True:
        print("\nEscolha o tipo de frete:")
        print("1 - Frete por transportadora - R$ 100.00")
        print("2 - Frete por Sedex - R$ 200.00")
        print("0 - Retirar pedido na fábrica - R$ 0.00")
        opcao = input(">>").strip()
        if opcao == "1":
            return "Transportadora", 100
        elif opcao == "2":
            return "Sedex", 200
        elif opcao == "0":
            return "Retirar", 0
        else:
            print("Opção inválida. Tente novamente.")

# Código principal
modelo_escolhido, valor_unitario = escolha_modelo()
quantidade, desconto = num_camisetas()
frete_tipo, valor_frete = frete()

# Aplica o desconto
quantidade_com_desconto = quantidade * (1 - desconto)

# Calcula subtotal e total
subtotal = valor_unitario * quantidade_com_desconto
total = subtotal + valor_frete

# Exibe o resultado detalhado como no exemplo
print("\n" + "=" * 50)
print("Resumo do Pedido:")
print(f"Modelo: {modelo_escolhido} - R$ {valor_unitario:.2f}")
print(f"Quantidade (com desconto): {quantidade_com_desconto:.0f}")
print(f"Frete ({frete_tipo}): R$ {valor_frete:.2f}")
print("-" * 50)
print(f"Total: R$ {total:.2f}")
print("=" * 50)
