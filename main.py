import aluno
import cadastro
import menu
import validacoes

def main():
    c = cadastro.Cadastrar()
    while True:
        opcao = menu.opcoes()
        if not validacoes.validar_opcao(opcao):
            print("Opção inválida.")
            continue
        if opcao == "1":
            nome = input("Nome do aluno: ")
            idade = input("Idade do aluno:")
            if validacoes.validar_nome(nome) and validacoes.validar_idade(idade):
                c.cadastrar_aluno(nome, int(idade))
        elif opcao == "2":
            c.lista_alunos()
        elif opcao == "3":
            nome = input("Nome: ")
            if nome in c.alunos:
                c.buscar_aluno(nome)
        elif opcao == "4":
            nome = input("Nome: ")
            if nome in c.alunos:
                c.atualizar_notas(nome)
        elif opcao == "5":
            nome = input("Nome: ")
            if nome in c.alunos:
                c.excluir_aluno(nome)
        elif opcao == "6":
            print("Saindo do programa.")
            break
        else:
            print("Opção inválida. Tente novamente.")



if __name__ == "__main__":
    main()