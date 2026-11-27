x = 10 # while repete enquanto a condição for verdadeira

while x > 0:
    print(x)
    x -= 1

total = 0 # soma os numeros digitados ate a pessoa digitar 1
soma = 0

while total != 1:
    total = int(input('Digite um número: '))
    if total != 1:
        soma += total

print(f'A soma dos números digitados é: {soma}')