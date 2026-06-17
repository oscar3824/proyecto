print("Juego")
print()
vidas = 5

while vidas>=1: 
    vidas -=1
    print("perdio una vida le quedan: " + str(vidas))

print("El juego a terminado, no le quedan mas vidas")

print("*****************************")
contador = 0

while contador < 5:
    contador +=1
    print("Esta es la iteracion: "+ str(contador))
print("El bucle a terminado")

print("*****************************")

contadorElefantes = 1

while contadorElefantes <= 20:
    print(str(contadorElefantes) + " Elefantes se balanceaban sobre la tela de una araña")
    contadorElefantes += 1
print("No hay mas elefantes")

print("*****************************")

elefantes = 1
telaResiste = "SI"

while telaResiste == "SI":
    print(str(elefantes) + " Elefantes se balanceaban sobre la tela de una araña")
    elefantes +=1
    telaResiste = input("La tela resiste?: ")

print("La tela se rompio")