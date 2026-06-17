from random import randint

dado = 0
contador = 0
puntaje = 0

while contador <= 10 and puntaje < 38:
    dado = randint(1,6)
    print(dado)
    puntaje = puntaje + dado
    contador +=1
print(f"El puntaje total es: {puntaje}")

if puntaje >= 38:
    print("Enhorabuena Ganaste")
else:
    print("Lo siento perdiste")