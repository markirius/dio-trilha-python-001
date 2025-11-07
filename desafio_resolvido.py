def menu():
    options = """
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [n] Nova conta
    [l] Listar contas
    [u] Novo Usuário
    [q] Sair
    """
    return input(options)


def depositar(saldo, valor, extrato):
    if valor <= 0:
        print("Falha na Operação: valor informado não é válido")
        return saldo, extrato

    saldo += valor
    extrato += f"Deposito: R$ {valor:.2f}\n"
    print("Deposito realizado com sucesso!")
    return saldo, extrato


def sacar(saldo, valor, extrato, limite, numero_saques, limite_saques):
    if valor <= 0:
        print("Falha na Operação: valor inválido!")
        return saldo, extrato

    if valor > saldo:
        print("Falha na Operação: Saldo insuficiente!")
    elif valor > limite:
        print("Falha na Operação: Saque excede o seu limite diário")
    elif numero_saques >= limite_saques:
        print("Falha na Operação: Limite de saques diário excedido!")
    else:
        saldo -= valor
        extrato += f"Saques: R$ {valor:.2f}\n"
        numero_saques += 1
        print("Saque realizado com sucesso!")

    return saldo, extrato


def exibir_extrato(saldo, extrato):
    if extrato:
        print(extrato)
    else:
        print("Não foram realizadas movimentações.")
    print(f"\nSaldo: R$ {saldo:.2f}")


def cadastro_usuario(usuarios):
    cpf = input("Insira o CPF (apenas números): ")

    if filtrar_usuario(cpf, usuarios):
        print("Falha na Operação: CPF já cadastrado!")
        return

    nome = input("Digite seu nome completo: ")
    data_nascimento = input("Digite sua data de nascimento (dd-mm-aaaa): ")
    endereco = input("Digite seu endereço (rua - nro - bairro - cidade/sigla - estado): ")

    usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})
    print("Novo Usuário Inserido no Sistema")


def filtrar_usuario(cpf, usuarios):
    return next((usuario for usuario in usuarios if usuario["cpf"] == cpf), None)


def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("Informe o CPF do usuário: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("Conta criada com sucesso!")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}

    print("Falha na Operação: Usuário não encontrado, criação de conta encerrada!")


def listar_contas(contas):
    if not contas:
        print("Nenhuma conta encontrada.")
        return

    for conta in contas:
        print(f"""
        Agência: {conta['agencia']}            
        C/C: {conta['numero_conta']}          
        Titular: {conta['usuario']['nome']}   
        """)


def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"
    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios, contas = [], []

    while True:
        opcao = menu()

        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))
            saldo, extrato = depositar(saldo, valor, extrato)

        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))
            saldo, extrato = sacar(saldo, valor, extrato, limite, numero_saques, LIMITE_SAQUES)

        elif opcao == "e":
            exibir_extrato(saldo, extrato)

        elif opcao == "u":
            cadastro_usuario(usuarios)

        elif opcao == "n":
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)

            if conta:
                contas.append(conta)

        elif opcao == "l":
            listar_contas(contas)

        elif opcao == "q":
            print("Saindo do sistema.")
            break

        else:
            print("Operação inválida. Por favor, selecione novamente a operação desejada.")


if __name__ == "__main__":
    main()