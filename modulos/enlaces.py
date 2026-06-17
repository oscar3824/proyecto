from urllib.request import urlopen 
r = urlopen("https://www.python.org/")
contenido = r.read().decode("utf-8")
print(len(r.read()))
print(contenido)