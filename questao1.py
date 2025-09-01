#mensagem de boas vindas
print("Bem vindo a loja do Bruno Allan")

#input do valor do pedido
valorDoPedido = float(input("Digite o valor do pedido: "))

#input da quantidade de parcelas
quantidadeParcelas = int(input("Digite a quantidade de parcelas: "))

#inicializa com juros 0
juros = 0

#estrutura de decisão para definir o juros
if quantidadeParcelas < 4:
    juros = 0
elif quantidadeParcelas >= 4 and quantidadeParcelas < 6:
    juros = 0.04
elif quantidadeParcelas >= 6 and quantidadeParcelas < 9:
    juros = 0.08
elif quantidadeParcelas >= 9 and quantidadeParcelas < 13:
    juros = 0.16
else:
    juros = 0.32

#calcula o valor de cada parcela
valorDaParcela = valorDoPedido * (1 + juros) / quantidadeParcelas

#calcula o valor total parcelado
valorTotalParcelado = valorDaParcela * quantidadeParcelas

#exibe os resultados ao usuário
print("Valor Total Parcelado: R$", round(valorTotalParcelado, 2))
print("Valor de Cada Parcela: R$", round(valorDaParcela, 2))