mensaje = input("Digita el tuit: ")
longitud = len(mensaje)

if longitud <= 280 and longitud > 0 :
    print(longitud)
    print("El tuit fue enviado")
else:
    print("El mensaje no fue enviado")

print("**************************")

idioma = input("Digita tu idioma: ")

if idioma == "ingles":
    print("Hello")
elif idioma == "frances" :
    print("Bonjour")
elif idioma == "italiano":
    print("ciao")
else:
    print("Lo sentimos no conocemos tu idioma")
