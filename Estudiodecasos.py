# ALGORITMOS DE ORDENAMIENTO

def burbuja(lista):
    datos = lista.copy()
    n = len(datos)

    for i in range(n):
        intercambio = False

        for j in range(0, n - i - 1):
            if datos[j] > datos[j + 1]:
                datos[j], datos[j + 1] = datos[j + 1], datos[j]
                intercambio = True

        if not intercambio:
            break

    return datos


def insercion(lista):
    datos = lista.copy()

    for i in range(1, len(datos)):
        actual = datos[i]
        j = i - 1

        while j >= 0 and datos[j] > actual:
            datos[j + 1] = datos[j]
            j -= 1

        datos[j + 1] = actual

    return datos


def quicksort(lista):
    if len(lista) <= 1:
        return lista.copy()

    pivote = lista[len(lista) // 2]

    menores = [x for x in lista if x < pivote]
    iguales = [x for x in lista if x == pivote]
    mayores = [x for x in lista if x > pivote]

    return quicksort(menores) + iguales + quicksort(mayores)


# ALGORITMOS DE BUSQUEDA

def busqueda_lineal(lista, valor):
    for elemento in lista:
        if elemento == valor:
            return True

    return False


def busqueda_binaria(lista, valor):
    inicio = 0
    fin = len(lista) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2

        if lista[medio] == valor:
            return True
        elif lista[medio] < valor:
            inicio = medio + 1
        else:
            fin = medio - 1

    return False


# ARBOL BINARIO DE BUSQUEDA

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


class ArbolBinario:
    def __init__(self):
        self.raiz = None

    def insertar(self, valor):
        self.raiz = self._insertar(self.raiz, valor)

    def _insertar(self, nodo, valor):
        if nodo is None:
            return Nodo(valor)

        if valor < nodo.valor:
            nodo.izquierdo = self._insertar(
                nodo.izquierdo, valor
            )
        elif valor > nodo.valor:
            nodo.derecho = self._insertar(
                nodo.derecho, valor
            )

        return nodo

    def buscar(self, valor):
        return self._buscar(self.raiz, valor)

    def _buscar(self, nodo, valor):
        if nodo is None:
            return False

        if nodo.valor == valor:
            return True

        if valor < nodo.valor:
            return self._buscar(nodo.izquierdo, valor)

        return self._buscar(nodo.derecho, valor)

    def inorden(self):
        resultado = []
        self._inorden(self.raiz, resultado)
        return resultado

    def _inorden(self, nodo, resultado):
        if nodo is not None:
            self._inorden(nodo.izquierdo, resultado)
            resultado.append(nodo.valor)
            self._inorden(nodo.derecho, resultado)


# PRUEBAS DE LOS ALGORITMOS

numeros = [50, 30, 20, 40, 70, 60, 80]

print("Lista original:", numeros)

print("Burbuja:", burbuja(numeros))
print("Insercion:", insercion(numeros))
print("QuickSort:", quicksort(numeros))

print("Busqueda lineal 60:",
      busqueda_lineal(numeros, 60))

ordenados = burbuja(numeros)

print("Busqueda binaria 60:",
      busqueda_binaria(ordenados, 60))


# PRUEBAS DEL ARBOL BINARIO

arbol = ArbolBinario()

for numero in numeros:
    arbol.insertar(numero)

print("Inorden del arbol:", arbol.inorden())

print("Buscar 60 en arbol:", arbol.buscar(60))
print("Buscar 90 en arbol:", arbol.buscar(90))
