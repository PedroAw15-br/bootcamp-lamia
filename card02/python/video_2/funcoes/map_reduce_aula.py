from functools import reduce

def somar_nota(delta):
    def mais_um(nota):
        return nota + delta
    return mais_um

notas = [8.5, 7.0, 9.1, 6.5, 5.0]  # map aplica a função em cada nota e gera uma lista nova

finais =  (map(somar_nota(1), notas))
print(list(finais))

def somar(a, b):  # reduce junta tudo num valor so, aqui somando as notas
    return a + b

total = reduce(somar, notas, 0 )
print(total)


#for n, nota in enumerate(notas):
#    notas[n] = nota + 1
#    if notas[n] > 10:
#        notas[n] = 10

#print(notas)


#for i in range(len(notas)):
#    notas[i] = notas[i] + 1


