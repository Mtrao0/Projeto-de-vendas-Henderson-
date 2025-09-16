list=[]

class Cachorro:
    def __init__(self, nome, raça, idade, valor):
        self.nome=nome
        self.raça=raça
        self.idade=idade
        self.valor=valor
        
    def adicionar_cachorro(self):
        list.append(self)


def mostrar_jogadores():
    print('jogadores')
    for Futebol in list:
         print(f'nome: {Futebol.nome},time: {Futebol.time},seleção: {Futebol.seleção},valor: {Futebol.valor}')


Futebol1 = Futebol1('Neymar' , 'Santos' , 'Brasil', 15000000)
Futebol2 = Futebol2('Memphis' , 'Corinthians' , 'Holanda' ,14000000)
Futebol3 = Futebol3('Yuri A.' , 'Corinthians' , 'Brasil' ,22000000)
Futebol4 = Futebol4('Garro' , 'Corinthians' , 'Argentina', 30000000)


Futebol1.adicionar_futebol()
Futebol2.adicionar_futebol()
Futebol3.adicionar_futebol()
Futebol4.adicionar_futebol()


mostrar_jogadores()


class nacionalidade(Futebol):
    def __init__(self, nome, time, seleção, valor):
        super().__init__(nome, time, seleção, valor)
        self.__seleção=seleção
        self.__valor=valor
        self.__nome=nome
        self.__time=time
