def soma(*nums):  # *nums junta os parametros numa tupla
    total = 0
    for n in nums:
        total += n
    print(f"A soma dos valores é {total}")
    print(type(nums))

def resultado(**kwargs):  # **kwargs junta os parametros nomeados num dicionario
    print(type(kwargs))
    status = 'aprovado' if kwargs['nota'] >= 7 else 'reprovado'
    return f"O aluno {kwargs['nome']} foi {status} com nota {kwargs['nota']}"