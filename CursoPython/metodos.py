#CADENAS

#Método count
str1 = "palabra"
str2 = "Texto corto"
str3 = "Un texto con más caracteristicas"

print(str1.count("a"))
print(str3.count("o"))
print(str2.count("to"))

#Método find
print(str1.find("l"))
#Se coloca un número para contar la letra a partir de esa posicción
print(str2.find("t"))
print(str2.find("t",4))
print(str2.find("t",7))
# Aquí el valor es -1 porque no hay mas letras "t"
print(str2.find("t",13))

#Método upper
print(str3.upper())
print(str3.capitalize())

print(str2.replace("corto", "largo"))
str3 = str3.replace("más", "menos")
print(str3)

#Método split
print(str3.split())
x = "55-38-23-46"
y = x.split('-')

print(y)
print("-".join(y))
print("*".join("hola"))

#crea una lista de palabras
z = str3.split()
#Se cuenta la cantidad de elementos en la lista
print(len(z))
