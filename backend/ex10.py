
saldo = 1000

while True:
    print("\n1 - Saque")
    print("2 - Depósito")
    print("3 - Transferência")
    print("4- Criar conta")
    print("5 - sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        valor = float(input("Valor do saque: "))

        if valor > 0 and valor <= saldo:
            saldo -= valor
            print("Saque realizado!")
        else:
            print("Saldo insuficiente ou valor inválido!")

    elif opcao == "2":
        valor = float(input("Valor do depósito: "))

        if valor > 0:
            saldo += valor
            print("Depósito realizado!")
        else:
            print("Valor inválido!")

    elif opcao == "3":
        valor = float(input("Valor da transferência: "))

        if valor > 0 and valor <= saldo:
            conta = input("Conta de destino: ")
            saldo -= valor
            print("Transferência realizada!")
        else:
            print("Valor inválido!")

    elif opcao == "4":
        nome = input("Qual o seu nome de usuario?")

        



        
        
    elif opcao == "5":
        print("Obrigado por utilizar nosso caixa eletrônico!")
        break

    else:
        print("Opção inválida! Escolha uma opção de 1 a 5.")
