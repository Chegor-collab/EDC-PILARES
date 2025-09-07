class Persona:
    # Colocan los atributos
    def __init__(self, nombre, edad ):
        # Registrando a mis atributos
        self.__nombre = nombre
        self.__edad = edad 

    # Métodos para argumentos privados
    # Método get (obtener o ver la información)
    def getNombre (self):
        return self.__nombre
    def getEdad(self):
        return self.__edad
    
    # Método set (cambiar el valor del atributo)
    def setNombre (self, nombre2):
        self.__nombre = nombre2
    def setEdad (self, edad2):
        self.__edad = edad2

class Cuenta:
    def __init__(self, titular, cantidad = 0):
        self.__titular = titular
        self.__cantidad = cantidad

    def mostrar (self):
        return f"nombre: {self.__titular.getNombre()}"
    
    def ingresar (self, cantidad):
        self.__cantidad = self.__cantidad + cantidad

    def retirar (self, cantidad):
        self.__cantidad = self.__cantidad - cantidad

    def getTitular (self):
        return self.__titular
    
    def getCantidad (self):
        return self.__cantidad
    
    def setCantidad (self, cantidad):
        self.__cantidad = cantidad
    
class CuentaJoven (Cuenta):
    def __init__(self, titular, cantidad = 0, bonificacion = 0):
        super().__init__(titular, cantidad)
        self.__bonificacion = bonificacion

    def titularValido (self):
        if self.getTitular().getEdad() >= 18 and self.getTitular().getEdad() < 25:
            return True
        else:
            return False
        
    def retirar (self, cantidad):
        if self.titularValido():
            self.setCantidad(self.setCantidad() - cantidad)

    def mostrar (self):
        return self.__bonificacion
    

#CREAR PERSONA Y CUENTA
persona1 = Persona("Sofia", 42)
persona2 = Persona("Daniel", 26)

cuenta1 = Cuenta(persona1)
cuenta2 = CuentaJoven(persona2)

cuenta1.ingresar(450)

cuenta2.ingresar(300)

cuenta2.retirar(298)

print(cuenta2.getCantidad())