import math
class matematica:

    def __init__(self,op1,op2):
        #funzione di inizializzazione 
        self.op1=op1
        self.op2=op2


    def somma (self):
        
        print(f'La somma è pari a: {self.op1+self.op2}')


    def divi(self):

        print(f'la divisione è {self.op1/self.op2}')


    def sott(self):

        print(f'la sottrazione è {self.op1-self.op2}')


    def molt(self):

        print(f'la moltiplicazione è {self.op1*self.op2}')


class matematica2(matematica):
    

    def __init__(self, op1,op4, op2):
        
        self.gianni=op4
        
        super().__init__(op1, op2)


    def fatt(self):

        tot=1
        for i in range(self.op1,0,-1):
            tot*=i
        return print(f'il fattoriale è {tot}')
    
    
class matematica3(matematica2):

    def radiceq(self):

        radice=math.sqrt(self.op1)
        
        return print(f'La radice è{radice}')


class mate4(matematica3):

    def sott(self):
        
        tot=self.op1-self.op2
        if tot>0:
            return print(f'Il risultato è differnza {tot}')
        else:
            return print('Il risultato è differenza 0')

