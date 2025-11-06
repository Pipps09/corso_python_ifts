class Conto_corrente:


    def __init__(self,numcc,nome_titolare,cog_titolare,filiale):

        if numcc<0 or numcc>100:
            print(f'Numero di cc non ammmesso {numcc}')
            raise('cc non ammesso')
            
        
        
        self.numcc=numcc
        self.nome_titolare=nome_titolare
        self.cog_titolare=cog_titolare
        self.filiale=filiale
        self.saldo=0.0 


    def deposita(self,importo ):
        
        self.saldo+=importo
        print(f'Il nuovo saldo è {self.saldo}')


    def preleva(self,importo):
        
        if importo>self.saldo:
            print('Fondi insufficenti')
        else:
            self.saldo-=importo
            print(f'Il nuovo saldo è {self.saldo}')

    def saldo(self):
        print(f'Il saldo del cc è di {self.saldo}')