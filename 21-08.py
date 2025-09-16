list = []

class Cachorro:
    def __init__(self, nome, raça, idade, valor):   
        self.__nome=nome
        self.__raça=raça
        self.__idade=idade
        self.__valor=valor

    def adicionar_cachorro(self):
        list.append(self)

    def get_nome(self):
     return self._nome
     def get_raça(self):
             return self._raça
    def get_idade(self):
             return self._idade
    def get_valor(self):
         return self._valor




    def mostrar_cachorro():
                 print('Cachorros: ')
    for cachorro in list:
        print(f'nome: {self.nome}, raça:{cachorro.raça}, idade: {cachorro.idade} , valor: {cachorro.valor}')


Cachorro1=Cachorro('iron' , 'pitbull' , '4 anos' , '700$')
Cachorro2=Cachorro('maze' , 'RND' , '3 anos' , '100$')
Cachorro3=Cachorro('tunico' , 'micro Shih Tzu' , '10 anos' , '1,900$')

Cachorro1.adicionar_cachorro()
Cachorro2.adicionar_cachorro()
Cachorro3.adicionar_cachorro()


mostrar_cachorro()

