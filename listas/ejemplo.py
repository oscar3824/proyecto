notas = []
suma = 0
cantidad =int(input("Cuantas notas se ingresaran: "))

for i in range(cantidad):
    nota= float(input("Ingrese nota: "))
    notas.append(nota)
    i+=1
    suma+=nota
print(notas)
promedio = suma/ len(notas)

print("las notas ingresadas fueron",notas)
print(f"el promedio de las notas es {promedio}")

