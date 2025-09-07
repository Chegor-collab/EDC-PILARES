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

class Cuenta:

    #Definimos atributos
    def __init__(self, titular, cantidad = 0):

        self.__titular = titular
        self.__cantidad = cantidad

    #Metodos get
    def mostrar(self):
        return f"nombre: {self.__titular.getNombre()}"
    
    def ingresar(self, cantidad):
        self.__cantidad =  self.__cantidad + cantidad

    def retirar(self, cantidad):
        self.__cantidad =  self.__cantidad - cantidad

    def getTitular(self):
        return self.__titular
    
    def getCantidad(self):
        return self.__cantidad

persona1 = Persona("Sebastian", 24)
cuenta1 = Cuenta(persona1)

print(cuenta1.mostrar())
cuenta1.ingresar(150)
print(cuenta1.getCantidad())
cuenta1.retirar(100)
print(cuenta1.getCantidad())