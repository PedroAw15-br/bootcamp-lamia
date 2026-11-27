from functools import reduce  # list comprehension: [o que vai pra lista  for item in lista  if teste]

alunos = [
    {"nome": "Pedro", "nota": 8.5},
    {"nome": "Maria", "nota": 7.0},
    {"nome": "João", "nota": 9.1},
    {"nome": "Ana", "nota": 6.5},
    {"nome": "José", "nota": 5.0}
]

somar = lambda a, b: a + b

#print([aluno['nota'] for aluno in alunos]) # list comprehension, [o que vai pra lista  for item in lista  if teste]
#print([aluno for aluno in alunos])

alunos_aprovados = [aluno for aluno in alunos if aluno['nota'] >= 7]  # com o if no final ele ja faz o papel do filter, nao precisa do lambda

notas_alunos_aprovados = [aluno['nota'] for aluno in alunos_aprovados]  # e aqui substitui o map, pegando so a nota de cada aprovado

total = reduce(somar, notas_alunos_aprovados, 0)

print(alunos_aprovados)
print(notas_alunos_aprovados)
print(total / len(alunos_aprovados))
