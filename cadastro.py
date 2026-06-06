import aluno
class Cadastrar():
    
    def __init__(self):
        self.alunos = {}


    def cadastrar_aluno(self, nome, idade):
        novo_aluno = aluno.Aluno(nome, idade)
        novo_aluno.adicionar_nota()
        novo_aluno.determinar_situacao()
        self.alunos[nome] = novo_aluno

    
    def lista_alunos(self):
        for estudantes in self.alunos.values():
            print(estudantes)

    
    def buscar_aluno(self, nome):
        if nome in self.alunos:
            print(self.alunos[nome])
        else:
            print("Aluno não encontrado.")

    
    def atualizar_notas(self, nome):
        if nome in self.alunos:
            self.alunos[nome].notas.clear()
            self.alunos[nome].adicionar_nota()
            self.alunos[nome].determinar_situacao()
            print(f"Notas do aluno {nome} atualizadas com sucesso.")
        else:
            print("Aluno não encontrado.")
        

    
    def excluir_aluno(self, nome):
        if nome in self.alunos:
            del self.alunos[nome]
            print(f"Aluno {nome} excluído com sucesso.")
        else:
            print("Aluno não encontrado.")