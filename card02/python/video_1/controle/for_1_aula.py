"""for i in range(10):  range(inicio, fim, passo), o fim nao entra
    print(i)

for i in range(1,11):
    print(i)

for i in range(1,11,2):
    print(i)
"""
#for i in range(0, 10, 2):
#    print(i)

num = [2, 3, 4, 5]  # o for tambem percorre listas, strings e dicionarios

#for i in num:
#    print(i)

tex = 'Python'

#for i in tex:
#    print(i)

produto = {
    'nome': 'Caneta',
    'preco': 2.5,
    'quantidade': 10
}

for r in produto:   # no dicionario o for passa pelas chaves
    print(r, produto[r])

for valor in produto.values():
    print(valor)