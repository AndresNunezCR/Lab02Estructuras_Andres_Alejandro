#ESTRUCTURAS DE DATOS Laboratorio #02 | Andres Nunez y Alejando Hernandez | Listas Doblemente enlazadas 





class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.siguiente = None
        self.anterior = None



class ListaDoblementeEnlazada:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    
    def listaVacia(self):
        return self.cabeza is None

    
    def cantidadElementos(self):
        return self.tamano

    
    def insertarInicio(self, nombre):
        nuevo = Nodo(nombre)

        if self.listaVacia():
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            nuevo.siguiente = self.cabeza   
            self.cabeza.anterior = nuevo  
            self.cabeza = nuevo             

        self.tamano += 1

    
    def insertarFinal(self, nombre):
        nuevo = Nodo(nombre)

        if self.listaVacia():
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            nuevo.anterior = self.cola        
            self.cola.siguiente = nuevo       
            self.cola = nuevo                

        self.tamano += 1

    
    def insertarMedio(self, posicion, nombre):
        if posicion <= 0:
            self.insertarInicio(nombre)
            return

        if posicion >= self.tamano:
            self.insertarFinal(nombre)
            return

        nuevo = Nodo(nombre)
        actual = self.cabeza

        # avanza hasta la posicion
        for i in range(posicion):
            actual = actual.siguiente

        nuevo.anterior = actual.anterior
        nuevo.siguiente = actual

        actual.anterior.siguiente = nuevo
        actual.anterior = nuevo

        self.tamano += 1

    
    def eliminarInicio(self):
        if self.listaVacia():
            print("La lista esta vacia")
            return

        if self.cabeza == self.cola:
            self.cabeza = None
            self.cola = None
        else:
            self.cabeza = self.cabeza.siguiente
            self.cabeza.anterior = None

        self.tamano -= 1
        print("Nombre eliminado correctamente")

    def eliminarFinal(self):
        if self.listaVacia():
            print("La lista esta vacia")
            return

        if self.cabeza == self.cola:
            self.cabeza = None
            self.cola = None
        else:
            self.cola = self.cola.anterior
            self.cola.siguiente = None

        self.tamano -= 1
        print("Nombre eliminado correctamente")

    
    def eliminarMedio(self, posicion):
        if self.listaVacia():
            print("La lista esta vacia")
            return

        if posicion < 0 or posicion >= self.tamano:
            print("Posicion invalida")
            return

        if posicion == 0:
            self.eliminarInicio()
            return

        if posicion == self.tamano - 1:
            self.eliminarFinal()
            return

        actual = self.cabeza

        # avanza hasta el nodo
        for i in range(posicion):
            actual = actual.siguiente

        
        actual.anterior.siguiente = actual.siguiente
        actual.siguiente.anterior = actual.anterior

        self.tamano -= 1
        print("Nombre eliminado correctamente")

    
    def imprimirAdelante(self):
        actual = self.cabeza

        while actual is not None:
            print(actual.nombre, end="")

            if actual.siguiente is not None:
                print(" <-> ", end="")

            actual = actual.siguiente

        print()

   
    def imprimirAtras(self):
        actual = self.cola

        while actual is not None:
            print(actual.nombre, end="")

            if actual.anterior is not None:
                print(" <-> ", end="")

            actual = actual.anterior

        print()

  
    def buscarNombre(self, nombreBuscado):
        actual = self.cabeza
        posicion = 0
        posiciones = []

        while actual is not None:
            if actual.nombre.lower() == nombreBuscado.lower():
                posiciones.append(posicion)

            actual = actual.siguiente          # avanza al siguiente nodo
            posicion += 1

        return posiciones

   
    def sustituir(self, posicion, nuevaPalabra):
        if posicion < 0 or posicion >= self.tamano:
            return False

        actual = self.cabeza

        
        for i in range(posicion):
            actual = actual.siguiente

        actual.nombre = nuevaPalabra         
        return True

    # ORDENAR ALFABETICAMENTE LA LISTA
    def ordenar(self):
        if self.cabeza is None:
            return

        huboCambio = True

        # ordenamiento burbuja
        while huboCambio:
            huboCambio = False
            actual = self.cabeza

            while actual.siguiente is not None:
                siguiente = actual.siguiente

                # compara los nombres
                if actual.nombre.lower() > siguiente.nombre.lower():
                    actual.nombre, siguiente.nombre = siguiente.nombre, actual.nombre
                    huboCambio = True

                actual = actual.siguiente

    # PASAR LA LISTA A TEXTO PARA EL REPORTE
    def listaComoTexto(self):
        actual = self.cabeza
        texto = ""

        while actual is not None:
            texto += actual.nombre

            if actual.siguiente is not None:
                texto += " <-> "

            actual = actual.siguiente

        return texto


# CARGAR LOS DATOS DESDE EL ARCHIVO
def cargarDatos(lista):
    try:
        with open("datos.txt", "r", encoding="utf-8") as archivo:
            for linea in archivo:
                nombre = linea.strip()

                # evita lineas vacias
                if nombre != "":
                    lista.insertarFinal(nombre)

        print("Lista cargada correctamente")
        print("Cantidad de elementos:", lista.cantidadElementos())
        return True

    except FileNotFoundError:
        print("Error: el archivo datos.txt no existe.")
        return False


# GENERAR EL ARCHIVO DE REPORTE
def generarReporte(lista):
    with open("Reporte.txt", "w", encoding="utf-8") as archivo:
        archivo.write("====================================\n")
        archivo.write(" REPORTE DE PALABRAS\n")
        archivo.write("====================================\n\n")

        archivo.write("Integrantes:\n")
        archivo.write("Andres Nunez\n")
        archivo.write("Alejandro Hernandez\n\n")

        archivo.write(
            "Cantidad de palabras: "
            + str(lista.cantidadElementos())
            + "\n\n"
        )

        archivo.write("LISTA ACTUAL:\n")
        archivo.write(lista.listaComoTexto() + "\n")

    print("Reporte.txt generado correctamente")


# MENU PRINCIPAL
def menu():
    lista = ListaDoblementeEnlazada()

    # carga los 100 nombres al iniciar
    if not cargarDatos(lista):
        return

    opcion = -1

    while opcion != 0:
        print("\n========== MENU ==========")
        print("1. Mostrar lista")
        print("2. Buscar nombre")
        print("3. Sustituir palabra")
        print("4. Ordenar lista")
        print("5. Insertar al inicio")
        print("6. Insertar en una posicion")
        print("7. Insertar al final")
        print("8. Eliminar al inicio")
        print("9. Eliminar en una posicion")
        print("10. Eliminar al final")
        print("11. Mostrar de cola a cabeza")
        print("12. Generar Reporte.txt")
        print("0. Salir")

        try:
            opcion = int(input("Elija una opcion: "))
        except ValueError:
            print("Ingrese una opcion numerica")
            continue

        if opcion == 1:
            print("\nLISTA:")
            lista.imprimirAdelante()

        elif opcion == 2:
            nombre = input("Digite el nombre que desea buscar: ")
            posiciones = lista.buscarNombre(nombre)

            if len(posiciones) > 0:
                print("Nombre encontrado en la(s) posicion(es):", posiciones)
            else:
                print("Nombre no encontrado")

        elif opcion == 3:
            try:
                posicion = int(input("Digite la posicion que desea sustituir: "))
                nuevaPalabra = input("Digite la nueva palabra: ")

                if lista.sustituir(posicion, nuevaPalabra):
                    print("Palabra sustituida correctamente")
                else:
                    print("Posicion invalida")

            except ValueError:
                print("La posicion debe ser un numero entero")

        elif opcion == 4:
            lista.ordenar()                    # ordena toda la lista
            print("Lista ordenada correctamente")
            lista.imprimirAdelante()

        elif opcion == 5:
            nombre = input("Digite el nombre: ")
            lista.insertarInicio(nombre)
            print("Nombre insertado correctamente")

        elif opcion == 6:
            try:
                posicion = int(input("Digite la posicion: "))
                nombre = input("Digite el nombre: ")
                lista.insertarMedio(posicion, nombre)
                print("Nombre insertado correctamente")
            except ValueError:
                print("La posicion debe ser un numero entero")

        elif opcion == 7:
            nombre = input("Digite el nombre: ")
            lista.insertarFinal(nombre)
            print("Nombre insertado correctamente")

        elif opcion == 8:
            lista.eliminarInicio()

        elif opcion == 9:
            try:
                posicion = int(input("Digite la posicion que desea eliminar: "))
                lista.eliminarMedio(posicion)
            except ValueError:
                print("La posicion debe ser un numero entero")

        elif opcion == 10:
            lista.eliminarFinal()

        elif opcion == 11:
            print("\nLISTA DE COLA A CABEZA:")
            lista.imprimirAtras()

        elif opcion == 12:
            generarReporte(lista)

        elif opcion == 0:
            print("Programa finalizado")

        else:
            print("Opcion invalida")


# MAIN
if __name__ == "__main__":
    menu()
