def suma5(x):
    return x+5

#print(suma5(12))
#print(suma5(-5))

#Objeto iterable
y=[5, 3, 11, 7, 10, 9]

#Funcion de MAP()
resultado = map(suma5, y)

#Funcion MAP con correos

def agregar(nombre):
    return nombre+"@correo.com"

nombres=["Javier", "Nicolle", "Sandra", "Erick"]
correos=map(agregar, nombres)
print(list(correos))

#Ejercicio 2 de la practica 9
#Obtener el cudadrado de la lista

def cuadrado(x):
    return x**2

lista=[1,2,3,4,5,6,7,8,9,10]
resultado=map(cuadrado, lista)
print(list(resultado))

