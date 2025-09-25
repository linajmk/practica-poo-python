
from datetime import datetime

class Venta:
    def __init__(self, cliente, lista_de_productos):
        self.cliente = cliente
        self.lista_de_productos = lista_de_productos
        self.fecha = datetime.now() #datetime se usa para traer la fecha
        self.total = self.calcular_total() #Una función nueva que vamos a ver

    def calcular_total(self): #Calcular total de la instancia self
        return sum(producto.precio for producto in self.lista_de_productos)
        #Sumatoria de los precios de la lista de productos es lo que va a calcular

    def registrar_venta(self):
        self.cliente.registrar_compra
        return f"Venta registrada: {self.mostrar_informacion()}"
    
    def mostrar_informacion(self):
        productos = ", ".join([producto.nombre for producto in self.lista_de_productos])
        # ", " esto significa que vamos a unir los productos utilizando una coma y espacio.
        #Sacamos el nombre de cada producto de la lista de productos
        return f"Cliente: {self.cliente.nombre}, Productos: {productos}, Total: {self.total}"