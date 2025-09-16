class Perfil(object):
    def __init__(self, nome, telefone, endereço, desde, ramo, curtidas):
        self.nome=nome
        self.telefone=telefone
        self.endereço=endereço
        self.desde=desde
        self.ramo=ramo
        self.curtidas=curtidas

    def imprimir (self):
        print(f'{self.nome},{self.telefone},{self.endereço},{self.desde},{self.ramo}')

    def curtir (self):
        self.curtidas+=1
    def obter_curtir(SELf):
        return SELf.curtidas
    
perfil=Perfil(f'BMW',12345678, 'rua: mario graccho','1916','carro','12765')
perfil.curtir()
perfil.imprimir()
print(perfil.obter_curtir)
