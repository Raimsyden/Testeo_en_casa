import random

def generar_numero_random():
    return random.randint(1, 10)

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def main():
    numero = generar_numero_random()
    
    arreglo_numeros = [numero]

    j = 0
    for j in range(4):
        nuevo_numero = generar_numero_random()
        arreglo_numeros.append(nuevo_numero)
    print("Números generados:", arreglo_numeros)

    # usar la implementación propia
    insertion_sort(arreglo_numeros)
    print("Números ordenados:", arreglo_numeros)

    arreglo_numeros.reverse()
    print("Números en orden inverso:", arreglo_numeros)



if __name__ == "__main__":
    main()
