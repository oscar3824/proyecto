nota1 = float(input("Ingrese la nota: "))
nota2 = float(input("Ingrese la nota: "))
nota3 = float(input("Ingrese la nota: "))
nota4 = float(input("Ingrese la nota: "))
nota5 = float(input("Ingrese la nota: "))

promedio = (nota1 + nota2 + nota3 + nota4 + nota5)/5

if promedio >= 3.5:
    print("Enhora Buena APROBASTE tu nota es: "+ str(promedio))
else:
    print("Que mal No APROBASTE tu nota es: "+ str(promedio))