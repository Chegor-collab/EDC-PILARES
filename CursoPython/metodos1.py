lista1=["a","b","c"]

print(lista1.pop(1))
print(lista1)

lista1.remove("c")
print(lista1)

lista2=[1,2,3,4,5,6]
lista2.reverse()
print(lista2)

#DICCIONARIO
bastaL= {"nombre":"Luis","apellido":"Linares","animal":"Lagarto"}
print(bastaL)

#para eliminar un par por completo. a pastir de uan clave
bastaL.pop("animal")
print(bastaL)


bastaL["ciudad"]= "León"
print(bastaL)

print(bastaL.get("animal"))



