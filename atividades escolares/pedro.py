list=[]

class Futebol:
    def __init__(self, nome, time, seleção, valor):
        self.nome=nome
        self.seleção=seleção
        self.time=time
        self.valor=valor
        
    def adicionar_futebol(self):
        list.append(self)


def mostrar_jogadores():
    print('jogadores')
    for Futebol in list:
         print(f'nome: {Futebol.nome},time: {Futebol.time},seleção: {Futebol.seleção},valor: {Futebol.valor}')


Futebol1 = Futebol('Neymar' , 'Santos' , 'Brasil', 15000000)
Futebol2 = Futebol('Memphis' , 'Corinthians' , 'Holanda' ,14000000)
Futebol3 = Futebol('Yuri A.' , 'Corinthians' , 'Brasil' ,22000000)
Futebol4 = Futebol('Garro' , 'Corinthians' , 'Argentina', 30000000)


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

        

            