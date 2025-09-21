#menu do sistema bancario
def menu():
        menu=  """

["d"] = "Depositar"
["s"] = "Saque"
["e"] = "Extrato"
["q"] = "Sair"
["nc"] = " Nova Conta"
["nu"] = "Novo usuario"
["lc"] = "Listar Contas"

=>"""
        return input(menu)

def depositar(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Deposito: \t {valor:.2f}\n"
        print("Deposito realizado com sucesso")

    else:
        print("Operação Falhou! O valor informado não é válido!")

    return saldo, extrato  

def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
        excedeu_saldo  = valor>saldo
        excedeu_limite = valor>limite
        
        if excedeu_saldo:
                print("\tTransação Não realizada! \n Saldo insuficiente para realizar a transação\n")

        elif excedeu_limite:
                print("\tTransação Não realizada! \n O valor do saque excede o limite permitido\n")
        
        elif numero_saques>=limite_saques:
                print("\tTransação Não realizada! \n Você atingiu o limite de saques permitidos\n")

        elif valor>0:
            saldo -= valor
            extrato += f"Saque realizado: {valor:.2f}\n"
            numero_saques += 1
            print("\n Saque realizado com sucesso!!!\n")
        
        else:
            print("\tOperação Falhou! \n O Valor informado é inválido!! \n")

        return saldo, extrato, numero_saques

def exibir_extrato(saldo, /, *, extrato):
    print("\n########### EXTRATO DE MOVIMENTAÇÕES #############")
    print("\t NÃO EXISTE MOVIMENTAÇÕES NA CONTA" if not extrato else extrato)
    print("\n__________________________________________________")
    print(f"\t SALDO R${saldo:.2f}\n")
    print("______________________________________________________")

def criar_usuario(usuarios):
        cpf = input("Informe seu CPF (somente numeros):  ")
        usuario = filtrar_usuario(cpf, usuarios)

        if usuario:
                print("Ja existe o usuario com esse CPF!")
                return
                
        nome = input("Informe o nome Completo:  ")
        data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa):  ")
        endereco = input("infome seu enderaço (logradouro, nro - bairro - cidade/sigla estado): ")
        
        usuarios.append({"nome":nome, "data_nascimento":data_nascimento, "cpf":cpf, "endereco":endereco})
        
        print("/t Usuario Cadastrado com SUCESSO!!!\n")

    
def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None       

def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("Informe o CPF do usuario:  ")
    usuario = filtrar_usuario(cpf, usuarios)
   
    if usuario:
        print( "\n Conta criada com sucesso\n")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario} 
    
    print("\n Usuario Não Encontrado!")

def listar_contas(contas):
    for conta in contas:
        linha = f"""\
            Agência: \t {conta["agencia"]}
            C/C: \t\t {conta["numero_conta"]}
            Titular: \t {conta["usuario"]["nome"]}
        """
        print("=" *100)
        print(linha)

def main():
        saldo = 0
        limite = 500
        extrato = ""
        numero_saques=0
        LIMITE_SAQUES = 3
        AGENCIA = "0001"
        usuarios =[]
        contas = []

        while True:
                opcao = menu()
                if opcao == "d":
                        valor=float(input("Informe o valor do deposito:  "))
                        saldo, extrato = depositar(saldo, valor, extrato)

                elif  opcao=="s":
                        valor=float(input("Informe o valor do saque:  "))

                        saldo, extrato, numero_saques = sacar(
                                saldo=saldo,
                                valor=valor,
                                extrato=extrato,
                                limite=limite,
                                numero_saques=numero_saques,
                                limite_saques=LIMITE_SAQUES
                        )
                elif opcao =="e":
                        exibir_extrato(saldo, extrato=extrato)
                
                elif opcao=="nu":
                        criar_usuario(usuarios)

                elif opcao=="nc":
                        numero_conta=(len(contas))+1
                        conta= criar_conta(AGENCIA, numero_conta, usuarios)
                        if conta:
                                contas.append(conta)                       
                elif opcao=="lc":
                        listar_contas(contas)

                elif opcao == "q":
                    break

main()