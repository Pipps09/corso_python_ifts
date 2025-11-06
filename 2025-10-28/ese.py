from animale import *

nome=input('Inserisci il nome del tuo animale: ')
tipo=input('Inserisci il tipo del tuo animale: ')


if tipo=='cane':
    
    b=Cane(tipo,nome)
    b.emmette_avviso()
    b.stampa_nome()

elif tipo=='gatto':

    c=gatto(tipo,nome)
    c.emmette_avviso()
    c.stampa_nome()

else:  

    a=Animale(tipo,nome)
    a.stampa_nome()
    a.emmette_avviso()
