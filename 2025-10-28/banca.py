from cc_obj import * 
from random import randint
from mie_funzioni import controlla_numero
filiale='Milano3'
nome=input('Nome: ')
cognome=input('Cognome: ')
numcc=randint(1,100)

cc=Conto_corrente(numcc,nome,cognome,filiale)

while True:
    importo =input('Inserisci l\'importo da versare: ')
    if controlla_numero(importo):
        importo=float(importo)
        break
cc.deposita(importo)


while True:
    importo=input('Importo da prelevare:  ')
    if controlla_numero(importo):
        importo=float(importo) 
        break

cc.preleva(importo)
cc.saldo