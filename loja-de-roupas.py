def escolha_modelo():
    while True:
        # Solicita que o usuário escolha um modelo de camiseta
        print("Escolha o modelo da camiseta:")
        print("MCS - Manga Curta Simples")
        print("MLS - Manga Longa Simples")
        print("MCE - Manga Curta com Estampa")
        print("MLE - Manga Longa com Estampa")

        escolha = input("Digite a sigla correspondente ao modelo: ").upper()

        # Verifica a escolha do usuário e retorna o preço e o nome do modelo
        if escolha == "MCS":
            return 1.8, "Manga Curta Simples"
        elif escolha == "MLS":
            return 2.1, "Manga Longa Simples"
        elif escolha == "MCE":
            return 2.9, "Manga Curta com Estampa"
        elif escolha == "MLE":
            return 3.2, "Manga Longa com Estampa"
        else:
            # Caso o usuário digite uma opção inválida, repete a pergunta
            print("Opção inválida. Tente novamente.")

def num_camisetas():
    while True:
        try:
            # Pergunta ao usuário o número de camisetas desejadas
            numero_camisetas = int(input("Digite o número de camisetas (Valor Máximo: 20000): "))
            if numero_camisetas > 20000:
                # Caso o número de camisetas ultrapasse o limite máximo
                print("Não aceitamos pedidos acima de 20000 camisetas.")
                continue

            desconto = 0
            if numero_camisetas >= 2000:
                desconto = 12
            elif numero_camisetas >= 200:
                desconto = 7
            elif numero_camisetas >= 20:
                desconto = 5

            # Retorna o número de camisetas com o desconto aplicado
            return numero_camisetas * (1 - desconto / 100)

        except ValueError:
            # Trata o caso de o usuário digitar um valor não numérico
            print("Valor inválido. Digite um número inteiro.")

def frete():
    while True:
        # Pergunta ao usuário pelo tipo de frete desejado
        print("Escolha o tipo de frete:")
        print("1. Frete por transportadora (R$100.00)")
        print("2. Frete por Sedex (R$200.00)")
        print("0. Retirar pedido na Fábrica (R$0.00)")

        tipo_frete = input("Digite o número correspondente ao tipo de frete: ")

        if tipo_frete == "1":
            return 100
        elif tipo_frete == "2":
            return 200
        elif tipo_frete == "0":
            return 0
        else:
            # Caso o usuário digite uma opção inválida, repete a pergunta
            print("Opção inválida. Tente novamente.")

def print_resumo_pedido(valor_unitario, numero_camisetas_desconto, valor_frete, modelo):
    # Função para imprimir o resumo do pedido
    print(f"""
    Resumo do Pedido:
    Modelo: {modelo}
    Quantidade: {numero_camisetas_desconto:.0f} unidades
    Frete: R$ {valor_frete:.2f}
    Total: R$ {(valor_unitario * numero_camisetas_desconto) + valor_frete:.2f}
    """)

def main():
    # Print do meu nome completo
    print("Bem vindos à Fábrica de Camisetas da Jaqueline Batista da Silva")

    try:
        # Obtenção dos valores principais para o pedido
        valor_unitario, modelo = escolha_modelo()
        numero_camisetas_desconto = num_camisetas()
        valor_frete = frete()

        # Cálculo do total a pagar
        valor_total = (valor_unitario * numero_camisetas_desconto) + valor_frete

        # Impressão do resumo do pedido com os valores obtidos
        print_resumo_pedido(valor_unitario, numero_camisetas_desconto, valor_frete, modelo)

        # Impressão do total a pagar
        print(f"Total a pagar: R$ {valor_total:.2f}")

    except Exception as e:
        # Tratamento de exceções genérico
        print("Ocorreu um erro inesperado:", e)

if __name__ == "__main__":
    main()
