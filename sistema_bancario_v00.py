menu = """

["d"] = "Depositar"
["s"] = "Saque"
["e"] = "Extrato"
["q"] = "Sair"

=>"""

saldo = 0
limite = 500
extrato = ""
numero_saques=0
LIMITE_SAQUES = 3

while True:

        opcao = input(menu)

        if opcao == "q":
            break
                
        elif opcao == "d":
                valor = float(input("Informe o valor do deposito:"))

                if valor > 0:
                        saldo += valor
                        extrato += f"Deposito: R$ {valor:.2f}\n"
                        print(f"Seu deposito no valor de R${valor:.2f} foi realizado com sucesso")
                else:
                        print("A Operação Falhou! O valor informado é inválido")
                        break

        elif opcao == "s":
                valor = float(input("Informe o valor do saque:"))

                excedeu_limite = valor > limite
                excedeu_saldo = valor > saldo
                excedeu_saques = numero_saques > LIMITE_SAQUES

                if excedeu_saldo:

                        print("Você não possui saldo suficiente para realizar a transação")
                
                elif excedeu_limite:
                        print("Limite por transação excedido")
                
                elif excedeu_saques:
                       print("Você atingiu o limite de 3 saques diários")
                
                elif valor > 0:
                        saldo -= valor
                        extrato += f"Saque realizado: R$ {valor:.2f}\n"
                        print(f"Saque no valor de R${valor:.2f} realizado com sucesso")
                        print(f"Seu saldo atualizado é de {saldo:.2f}")
                        numero_saques += 1
                        print(f"Você possui {LIMITE_SAQUES-numero_saques} saques disponível(is)")
                else:
                        print("O valor informado é inválido")
                                   
        elif opcao == "e":
               print("########### EXTRATO DE MOVIMENTAÇÕES #############")
               print("\n NÃO EXISTE MOVIMENTAÇÕES NA CONTA" if not extrato else extrato)
               print("\n\n__________________________________________________")
               print(f"\n SALDO R${saldo:.2f}\n")
               print("______________________________________________________")
        else:
            print("A opção desejada não existe, escolha a opção no menu anterior")