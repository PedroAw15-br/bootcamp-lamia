from functools import reduce

alunos = [
    {"nome": "Pedro", "nota": 8.5},
    {"nome": "Maria", "nota": 7.0},
    {"nome": "João", "nota": 9.1},
    {"nome": "Ana", "nota": 6.5},
    {"nome": "José", "nota": 5.0}
]

aluno_aprovado = lambda aluno: aluno['nota'] >= 7  # lambda é uma função sem nome, de uma linha so, que ja retorna o resultado
obter_nota = lambda aluno: aluno['nota']
somar = lambda a, b: a + b

#print(obter_nota(alunos[2]))

alunos_aprovados = list(filter(aluno_aprovado, alunos))  # filter passa cada aluno no lambda e so deixa os que deram True

notas_alunos_aprovados = map(obter_nota, alunos_aprovados)  # map transforma cada aluno (dicionario) so na nota dele

total = reduce(somar, notas_alunos_aprovados, 0)  # reduce vai somando as notas uma por uma, começando do 0

#print (list(alunos_aprovados))
print(total)

print(total / len(alunos_aprovados))  # a lista alunos continua igual, o filter e o map geram estruturas novas
