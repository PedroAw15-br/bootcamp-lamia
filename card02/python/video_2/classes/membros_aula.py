
class  contador:
    contador = 0 #atributo de classe

    #contador so do objeto
    def inc_maluco(self):
        self.contador = self.contador + 1
        return self.contador
    
    #aqui mexe na classe
    @classmethod
    def inc(cls):
        cls.contador += 1
        return cls.contador

    @classmethod
    def dec (cls):
        cls.contador -= 1
        return cls.contador

    @staticmethod
    def mais_um(n):
        return n + 1

c1 = contador()
print(c1.inc_maluco())
print(c1.inc_maluco())
print(c1.inc_maluco())
print(c1.inc_maluco())

print(contador.inc())  # volta pro 1, a classe continuava em 0
print(contador.inc())
# print(contador.inc())
# print(contador.dec())
# print(contador.dec())
# print(contador.dec())
# print(contador.mais_um(99))