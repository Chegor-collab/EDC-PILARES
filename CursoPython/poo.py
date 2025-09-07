class Persona:

    #Se colocan atributos
    def __init__(self, nombre, edad ):
        #Registrando a mis atributos
        self.__nombre = nombre
        self.__edad = edad
    
    #Métodos para argumentos privados
    #Método get (Obtener o ver la información)
    def getNombre(self):
        return self.__nombre
    def getEdad(self):
        return self.__edad
    
    #Método set (Cambiar el valor del atributo)
    def setNombre(self, nombre2):
        self.__nombre = nombre2
    def setEdad(self, edad2):
        self.__edad = edad2

#Creamos objetos
objeto1 = Persona("Sebastian", 24)

#Utilizo mi metodo get    
print(objeto1.getNombre())
print(objeto1.getEdad())

#Utilizo mi metodo set
objeto1.setNombre("Josafat")
print(objeto1.getNombre())

objeto1.setEdad(25)
print(objeto1.getEdad())

#Metodos/Funciones
    #def saludo (self):

        #return "Hola"
    
#objeto1 = Persona("Sebastian", 24)
#print(objeto1.saludo())

class Emocion:
    def saludar(self):
        return "Hola"

class Furia (Emocion):
    pass 

objeto2 = Emocion()
print(objeto2.saludar())

objeto3 = Furia()
print(objeto3.saludar())
    
    
    
    
    