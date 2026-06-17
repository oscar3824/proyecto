import random as rd

puntosVidaDragon = 25

def tirarDado(lados):
    lado = rd.randint(1, lados)
    return lado

def atacarDragon():
    sumaTiros = tirarDado(20) + tirarDado(4)
    return sumaTiros
puntosVidaDragon = puntosVidaDragon - atacarDragon()

print("Los puntos de vida del dragon son: " + str(puntosVidaDragon))