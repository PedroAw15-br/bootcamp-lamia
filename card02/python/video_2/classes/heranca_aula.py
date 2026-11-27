
class carro:
    def __init__(self):
        self.__velocidade = 0

    @property
    def velocidade(self):
        return self.__velocidade

    def acelerar(self):
        self.__velocidade += 5
        return self.__velocidade

    def frear(self):
        self.__velocidade -= 5
        return self.__velocidade


class Uno(carro):  # herda tudo do Carro, nao muda nada
    pass

class ferrari(carro):
    # chama o acelerar sduas vezes, entao vai de 10 em 10
    def acelerar(self):
        super().acelerar()
        return super().acelerar()


c1 = ferrari()  # antes testei com Carro() e Uno(), ia de 5 em 5
print(c1.acelerar())
print(c1.acelerar())
print(c1.acelerar())
print(c1.frear())
print(c1.frear())
print(c1.frear())