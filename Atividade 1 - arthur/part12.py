alunos = []

for i in range(3):
    print(f"\nCadastro do aluno {i+1}")

    nome = input("Nome: ")
    idade = int(input("Idade: "))

    notas = []
    for j in range(3):
        nota = float(input(f"Nota {j+1}: "))
        notas.append(nota)

    aluno = {
        "nome": nome,
        "idade": idade,
        "notas": notas
    }

    alunos.append(aluno)

print("\nResultados:")

for aluno in alunos:
    media = sum(aluno["notas"]) / 3
    print(f"{aluno['nome']} - Média: {media:.2f}")