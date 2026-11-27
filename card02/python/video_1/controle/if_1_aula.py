nota = float(input('Digite a nota do aluno: ')) 

if nota >= 9:  # testa do maior pro menor, so entra no primeiro que for verdadeiro
    print('Parabéns, você tirou um A')
    print('Continue assim')
elif nota >= 7:
    print('Passou')
elif nota >= 5:
    print('Recuperação')
else:
    print('Reprovado')    

print(nota)