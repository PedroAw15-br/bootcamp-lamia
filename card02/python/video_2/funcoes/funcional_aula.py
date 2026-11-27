def soma(a = 0, b = 0):
    return a + b


somar = soma   # função pode ser guardada numa variavel
print(somar(1, 2))

def operacao(a, b, funcao):  # e tambem passada como parametro pra outra função
    return funcao(a, b)

resultado = operacao(1, 2, soma)

def parcial(a):  # função que retorna outra função
    def concluir_s(b):
        return a + b
    return concluir_s

fn = parcial(10)
resultado = fn(20)

print(resultado)

f = parcial(2)(3)

print(f)