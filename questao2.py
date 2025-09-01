# Mensagem de boas-vindas e menu
print("Bem-vindo a loja de marmitas do Bruno Allan Ferreira e Silva!")

# Exibe o menu
print("Menu de opções:")
print("Sabores disponíveis:")
print("BA - Bife Acebolado")
print("FF - Filé de Frango")
print("Tamanhos disponíveis:")
print("P - Pequeno")
print("M - Médio")
print("G - Grande")

# Inicializa o acumulador do valor total
totalPedido = 0

# Loop principal do programa
while True:
    # Solicita o sabor
    sabor = input("Digite o sabor desejado (BA/FF): ").upper()

    if sabor != "BA" and sabor != "FF":
        print("Sabor inválido. Tente novamente.")
        continue  # Volta ao início do while

    # Solicita o tamanho
    tamanho = input("Digite o tamanho desejado (P/M/G): ").upper()

    if tamanho != "P" and tamanho != "M" and tamanho != "G":
        print("Tamanho inválido. Tente novamente.")
        continue  # Volta ao início do while

# Determina o preço com if aninhado
    if sabor == "BA":
        if tamanho == "P":
            preco = 16
        elif tamanho == "M":
            preco = 18
        else:
            preco = 22
    elif sabor == "FF":
        if tamanho == "P":
            preco = 15
        elif tamanho == "M":
            preco = 17
        else:
            preco = 21

# Soma o preço ao acumulador
    totalPedido += preco
    print(f"Item adicionado ao pedido: R$ {preco:.2f}")

# Pergunta se o usuário deseja pedir mais alguma coisa
    resposta = input("Deseja pedir mais alguma coisa? (S/N): ").upper()

    # Se sim, repete o loop
    if resposta == "S":
        continue  # Volta ao início do while
    else:
        break  # Encerra o loop

# Exibe o valor total do pedido
print(f"\nO valor total do seu pedido foi: R$ {totalPedido:.2f}")