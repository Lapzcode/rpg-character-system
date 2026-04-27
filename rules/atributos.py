import math

valor_atributoMin = 0 #Mudar para 8 depois

# LISTA DE ATRIBUTOS

ATRIBUTOS = [

    "forca",
    "vigor",
    "agilidade",
    "destreza",
    "luta",
    "intelecto",
    "prontidao",
    "presenca"

]

# MODIFICADORES DE ATRIBUTOS

def calcular_mods(valor):

    if valor <= 9:
        return -1

    mod = math.floor((valor - 10) / 2)
    return mod

def listar_mods(forma):

    mods = {}

    for atributo in ATRIBUTOS:
        valor = forma.get(atributo, valor_atributoMin)
        mods[atributo] = calcular_mods(valor)

    return mods

# CÁLCULOS DE ESTATÍSTICAS VITAIS

def calcular_vidaMax(vigor, nivel_poder):

    modVigor = calcular_mods(vigor)

    vidaMax = vigor + (nivel_poder * modVigor) + 20

    return vidaMax