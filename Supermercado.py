#ESTRUCTURAS DE DATOS TAREA 01 | Andres Nunez y Alejando Hernandez | Listas Doblemente enlazadas, pilas y colas 

class Producto:
    def __init__(self, id, nombre, precio, pais, existencias):
        self.id = id 
        self.nombre = nombre 
        self.precio = precio 
        self.pais = pais 
        self.existencias = existencias 

class Nodo():
    def __init__(self, producto):
        self.producto = producto 
        self.siguiente = None 
        self.anterior = None 


class ListaDoblementeEnlazada():
    def __init__(self):
        self.cabeza = None 
        self.cola = None 
        self.tamano = 0 

    def listaVacia(self):
        return self.cabeza is None #si cabeza es NONE, no existe ningun nodo 

        #IngresarProducto -> 2 casos (lista vacia y normal)

    def ingresarProducto(self, producto): 
        nuevo = Nodo(producto)

        if self.listaVacia():
            self.cabeza = nuevo 
            self.cola = nuevo 

        else:
            nuevo.anterior = self.cola      #el nuevo nuevo apunta hacia atras con la cola 
            self.cola.siguiente = nuevo     #cola apunta hacia adelante al nuevo nodp

            self.cola = nuevo #ahora nuevo es la cola 

        self.tamano = self.tamano + 1 #aumento tamano 


    #BUSCAR PRODUCTO POR ID 

    def buscarProducto(self,id):
        actual = self.cabeza 

        while actual is not None:
            if actual.producto.id == id:
                return actual.producto
            actual = actual.siguiente 

        return None 

    #ELIMINAR PRODUCTO POR ID 

    def eliminarProducto(self, id):
        actual = self.cabeza 

        while actual is not None and actual.producto.id != id:
            actual = actual.siguiente 

        if actual is None:
            print("Producto no encontrado")
            return 

        #si estamos eliminando la CABEZA, cabeza pasa al siguiente nodo osea desconcetamos 
        if actual == self.cabeza:
            self.cabeza = actual.siguiente  
# --------------
        # Si todavía quedaron nodos...
            if self.cabeza is not None:

                # La nueva cabeza ya no tiene anterior.
                self.cabeza.anterior = None
            else:
                # Si no quedó ningún nodo,
                # también debemos limpiar la cola.
                self.cola = None
        # Si estamos eliminando la cola...
        elif actual == self.cola:
            # La cola pasa al nodo anterior.
            self.cola = actual.anterior

            # La nueva cola ya no tiene siguiente.
            self.cola.siguiente = None

        # Si estamos eliminando un nodo del medio...
        else:

            # El nodo anterior salta al nodo eliminado y apunta directamente al siguiente.
            actual.anterior.siguiente = actual.siguiente
            # El nodo siguiente también salta al eliminado y apunta directamente al anterior.

            actual.siguiente.anterior = actual.anterior
        # Como eliminamos un nodo, reducimos el tamaño.
        self.tamano -= 1
        print("Producto eliminado correctamente")

        #mostrar productos RECURSIVAMENTE 
    def mostrarRecursivamente(self, actual=None, primera=True):

        #la primera vez, empezamos desde cabeza 
        if primera:
            actual = self.cabeza 

        #caso base (final)
        if actual is None:
            return 

        print(
            "ID:", actual.producto.id,
            "| Nombre:", actual.producto.nombre,
            "| Precio:", actual.producto.precio,
            "| País:", actual.producto.pais,
            "| Existencias:", actual.producto.existencias
        )

        # aca la llamada recursiva, se repite 
        self.mostrarRecursivamente(actual.siguiente, False)     


    #crear COLA de productos que NO TIENEN EXISTENCIAS 
    def generarColaSinExistencias(self):
        cola = Cola() 

        actual = self.cabeza 

        while actual is not None:
            if actual.producto.existencias == 0:
                cola.encolar(actual.producto)

            actual = actual.siguiente 

        return cola 


    #DICCIONARIO CON : pais: frecuencia metodo 
    def generarFrecuencias(self):
        frecuencias = {}

        actual = self.cabeza 

        while actual is not None: 
            pais = actual.producto.pais 

            if pais in frecuencias:
                frecuencias[pais] += 1

            else : 
                frecuencias[pais] = 1 

            actual = actual.siguiente 

        return frecuencias 


    #REPORTE .txt -> lo que debe recuperar el supermercado (precio * existencias de cada producto)
    def generarReporte(self, nombreArchivo="reporte.txt"):
        actual = self.cabeza 
        total = 0 

        archivo = open(nombreArchivo, "w", encoding="utf-8") #se abre el archivo en modo escritura

        while actual is not None:
            subtotal = actual.producto.precio * actual.producto.existencias #precio * existencias de ese producto
            total += subtotal 

            archivo.write(
                "ID: " + str(actual.producto.id) +
                " | Nombre: " + actual.producto.nombre +
                " | Subtotal: " + str(subtotal) + "\n"
            )

            actual = actual.siguiente 

        archivo.write("\nTOTAL A RECUPERAR: " + str(total)) #suma de todos los subtotales

        archivo.close() 

        return total 


#CLASE COLA -> la usa generarColaSinExistencias para armar la lista de compras
class NodoCola():
    def __init__(self, producto):
        self.producto = producto 
        self.siguiente = None 

class Cola():
    def __init__(self):
        self.frente = None 
        self.final = None 

    def colaVacia(self):
        return self.frente is None 

    #ENCOLAR -> entra por el final
    def encolar(self, producto):
        nuevo = NodoCola(producto)

        if self.colaVacia():
            self.frente = nuevo 
            self.final = nuevo 
        else:
            self.final.siguiente = nuevo 
            self.final = nuevo 

    #DESENCOLAR -> sale por el frente
    def desencolar(self):
        if self.colaVacia():
            print("La cola esta vacia")
            return None 

        productoSaliente = self.frente.producto 
        self.frente = self.frente.siguiente 

        if self.frente is None:
            self.final = None 

        return productoSaliente 

    def mostrar(self):
        actual = self.frente 
        while actual is not None:
            print("ID:", actual.producto.id, "| Nombre:", actual.producto.nombre)
            actual = actual.siguiente 


#MENU -> ingresar, eliminar, buscar, cola sin existencias, frecuencias y reporte
def menu():
    lista = ListaDoblementeEnlazada()
    opcion = -1 

    while opcion != 0:
        print("\n1. Ingresar producto")
        print("2. Eliminar producto")
        print("3. Buscar producto")
        print("4. Ver cola de productos sin existencias") #productos con existencias en 0
        print("5. Ver frecuencias por pais") #cuenta cuantos productos hay por pais
        print("6. Generar reporte (archivo.txt)") #suma precio * existencias
        print("0. Salir")

        opcion = int(input("Elija una opcion: "))

        if opcion == 1:
            id = int(input("ID: "))
            nombre = input("Nombre: ")
            precio = float(input("Precio: "))
            pais = input("Pais de origen: ")
            existencias = int(input("Existencias: "))

            lista.ingresarProducto(Producto(id, nombre, precio, pais, existencias))
            print("Producto ingresado correctamente")

        elif opcion == 2:
            id = int(input("ID del producto a eliminar: "))
            lista.eliminarProducto(id)

        elif opcion == 3:
            id = int(input("ID del producto a buscar: "))
            producto = lista.buscarProducto(id)

            if producto is None:
                print("Producto no encontrado")
            else:
                print("ID:", producto.id, "| Nombre:", producto.nombre,
                      "| Precio:", producto.precio, "| País:", producto.pais,
                      "| Existencias:", producto.existencias)

        elif opcion == 4:
            cola = lista.generarColaSinExistencias() #arma la cola a partir de la lista enlazada
            cola.mostrar()

        elif opcion == 5:
            print(lista.generarFrecuencias()) #imprime el diccionario pais:frecuencia

        elif opcion == 6:
            total = lista.generarReporte("reporte.txt")
            print("Reporte generado en reporte.txt | Total a recuperar:", total)


if __name__ == "__main__":
    menu()
             