def dividir(a, b):
    return a / b


def dividir_con_if(a, b):

    if b == 0:   
     return None
     return a / b


def dividir_con_exec(a, b):
    # Usando try/except
    try:
        return a / b
    except ZeroDivisionError:
        return None
    
    print(dividir_con_exec(10, 2) )