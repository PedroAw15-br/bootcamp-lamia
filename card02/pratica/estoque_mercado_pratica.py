from functools import reduce

#estoque de um mercadinho

class Produto:
    def __init__(self, nome, preco, quantidade = 0):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    #preço vezes quantidade
    def total(self):
        return self.preco * self.quantidade

    def vender(self, qtd):
        if qtd > self.quantidade:
            print('nao tem tudo isso de', self.nome)
        else:
            self.quantidade -= qtd
            print('vendido, sobrou', self.quantidade)


#alimento é um produto mas com validade
class Alimento(Produto):
    def __init__(self, nome, preco, quantidade, validade):
        super().__init__(nome, preco, quantidade)
        self.validade = validade


produtos = [
    Produto('maça', 2.5, 50),
    Produto('banana', 4, 10),
    Produto('chocolate', 12, 3),
    Alimento('leite', 5, 20, 3),
    Alimento('pao', 0.8, 40, 10)
]

for p in produtos:
    print(p.nome, p.preco, p.quantidade)

#menos de 5 ta acabando
acabando = list(filter(lambda p: p.quantidade < 5, produtos))
print('acabando:', list(map(lambda p: p.nome, acabando)))

total = reduce(lambda soma, p: soma + p.total(), produtos, 0)
print('valor do estoque:', total)

#so os alimentos que vencem em menos de 5 dias
vencendo = [p.nome for p in produtos if isinstance(p, Alimento) and p.validade < 5]
print('vencendo:', vencendo)

nome = ''
while nome != 'sair':
    nome = input('\nproduto: ')
    for p in produtos:
        if p.nome == nome:
            qtd = int(input('quantidade: '))
            p.vender(qtd)
