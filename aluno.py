class Aluno():
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        self.situacao = None
        self.notas = []


    def adicionar_nota(self):
        for trimestre in range(1, 4):
            try:
                nota = float(input(f"Nota do {trimestre}º trimestre: "))
                if 0 <= nota <= 10:
                    self.notas.append(nota)
                else:
                    print("Nota inválida. Por favor, insira um valor entre 0 e 10.")
            except ValueError:
                print("Valor inválido. Por favor, insira um número.")

    
    def calcular_media(self):
        if self.notas:
            media = sum(self.notas) / len(self.notas)
            return media
        else:
            return 0.0


    def determinar_situacao(self):
        media = self.calcular_media()
        if media >= 7:
            self.situacao = "Aprovado"
        elif media >= 5:
            self.situacao = "Recuperação"
        elif media >= 0:
            self.situacao = "Reprovado"
        else:
            self.situacao = "Média inválida"

    
    def __str__(self):
        return (f"Nome: {self.nome} | "
            f"Idade: {self.idade} | "
            f"Média: {self.calcular_media():.1f} | "
            f"Situação: {self.situacao}")