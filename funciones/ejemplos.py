

def duplicar(numero):
    doble = numero*2
    return doble
print(duplicar(5))
print(duplicar(12))
print(duplicar(39))
print(duplicar(546))
print(duplicar(68))

print("***********************")
base = 12
altura = 5

def areaTriangulo(h, b):
    areaT = (h*b)/2
    return areaT
print(areaTriangulo(altura, base))

print("***********************")

def areaCirculo(radio):
    areaC = (radio**2)* 3.1414
    return areaC

print(areaCirculo(13))

print("***********************")

def calculoDensidad(masa, volumen):
    den = masa/volumen
    return den

densidad = calculoDensidad(10,2)
print("La densidad del objeto es: " + str(densidad))

print("***********************")

def login (user, clave):
    if user == "admin" and clave == "2345":
        return "acceso permitido"
    else:
        return"acceso denegado"
    
usuario =input("Digita tu usuario: ")
contraseña =(input("Digita tu contraseña: "))

login(usuario,contraseña)


    