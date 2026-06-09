def validar_nome(nome):
    if nome.isalpha():
        return True
    else:
        print("Nome inválido.")
        return False

    
def validar_idade(idade):
    if idade.isnumeric() and 0 < int(idade) <= 100:
        return True
    else:
        print("Idade inválida.")
        return False


def validar_opcao(opcao):
    if opcao.isnumeric() and 1 <= int(opcao) <= 6:
        return True
    else:
        print("Opção inválida.")
        return False