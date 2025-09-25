
class Mascota:
    def __init__(self, nombre, edad, salud, precio):  #Constructor para dar los valores iniciales
        self.nombre = nombre
        self.edad = edad
        self.salud = salud
        self.precio = precio

    def actualizar_informacion(self, edad=None, salud=None, precio=None):  #Método de instancia porque usa self: donde decimos que "Nose" es como No asignado
        if edad:                     #Si hay una edad, es decir, no está en none, entonces:
            self.edad = edad         #Asigna a la edad, el valor de edad
        if salud:
            self.salud = salud
        if precio:
            self.precio = precio

    def mostrar_informacion(self):
        return f"Mascota: {self.nombre}, Edad: {self.edad}, Salud: {self.edad}, Precio: {self.precio}"
    


class Perro(Mascota):  #Clase que hereda de mascota
    def __init__(self, nombre, edad, salud, precio, raza, nivel_de_energia):
        super().__init__(nombre, edad, salud, precio)   #Llama al constructor de Mascota y deja que él cree y configure nombre, edad, salud y precio”. Así no duplicas código y mantienes el vínculo con la clase padre.
        self.raza = raza
        self.nivel_de_energia = nivel_de_energia

    def mostrar_caracteristicas(self):
        return f"Raza: {self.raza}, Nivel de energía: {self.nivel_de_energia}"



class Gato(Mascota):
    def __init__(self, nombre, edad, salud, precio, raza, independencia):
        super().__init__(nombre, edad, salud, precio)   #Super para poder pasarle esto al constructor padre
        self.raza = raza
        self.independencia = independencia

    def mostrar_caracteristicas(self):
        return f"Raza: {self.raza}, Idependencia: {self.independencia}"
    



# __init__ en Perro: para ampliar lo que heredas y añadir lo nuevo.
# super(): para reutilizar el constructor de la clase madre sin repetir código.
# Sin super(), perderías la inicialización de la clase padre y tendrías que reescribirla manualmente.
