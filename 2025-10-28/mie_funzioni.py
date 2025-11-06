def controlla_numero(num):
    try:
        num=float(num)
        valido=True
    except:
        valido=False
    if valido:
        if num>1000:
            valido=False
    return valido