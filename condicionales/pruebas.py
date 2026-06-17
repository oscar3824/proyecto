mensaje = input("Digita mensaje: ")
longitud = len(mensaje)
print(longitud)

if longitud <= 280 and longitud > 0:
    print("Tuit enviado con exito")
elif longitud < 500:
    print("Exediste el limite") 

print("***********************************")

idioma= input("Indique su idioma: ")
if idioma =="Ingles":
    print ("Hello")

elif idioma =="Frances":
    print ("Bonjour")

elif idioma =="Aleman":
    print ("Hallo")

elif idioma =="Español":
    print ("Hola")
else:
    print("El idioma ingresado no corresponde a ninugno de los idiomas")

print("***********************************")

edad= int(input("Ingrese su edad "))

if edad >= 16:
    print("Apto para conducir")

else:
    print("No apto para conducir")
    
print("***********************************")

gusto=input("ingrese su sabor de helado")  

if gusto== "chocolate":
    print("si hay este sabor")

elif gusto== "vainilla":
    print("si hay este sabor")

elif gusto== "fresa":
    print("si hay este sabor")

else:
    print("no hay este sabor")

