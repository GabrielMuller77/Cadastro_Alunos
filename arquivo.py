import json
import aluno
import cadastro

def salvar(alunos):
    dados = {}
    for nome, estudante in alunos.items():
        dados[nome] = {
            "Nome": estudante.nome,
            "Idade": estudante.idade,
            "Notas": estudante.notas,
            "Situação": estudante.situacao
        }
    with open("alunos.json", "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)


def carregar():
    alunos = {}
    try:
        with open("alunos.json", "r", encoding="utf-8") as f:
            dados = json.load(f)
            for nome, info in dados.items():
                novo_aluno = aluno.Aluno(info["Nome"], info["Idade"])
                novo_aluno.notas = info["Notas"]
                novo_aluno.situacao = info["Situação"]
                alunos[nome] = novo_aluno
        return alunos
    except FileNotFoundError:
        return {}
    

                