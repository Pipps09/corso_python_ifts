class Animale:
#classe padre

    def __init__(self,tipo,nome):
        #incapsulamento delle variabili 
        self.tipo=tipo
        self.nome=nome
    
    def stampa_nome(self):
        
        print(f'Il tuo animale è {self.nome} è un {self.tipo}')
    
    def emmette_avviso(self):
        
        print('fa un verso')

class Cane(Animale):
#eridatarietà della classe Animale 

    def __init__(self, tipo, nome):
        
        super().__init__(tipo, nome)


    def emmette_avviso(self):
        #overidding
        print('Il cane fa bau')


class gatto(Animale):
#eridatarietà della classe Animale    
    def __init__(self, tipo, nome):
        
        super().__init__(tipo, nome)


    def emmette_avviso(self):
        #overidding
        print('Il gatto fa miao') 
        