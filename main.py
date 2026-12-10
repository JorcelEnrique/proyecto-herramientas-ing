from operaciones_basicas import sumar, restar
from operaciones_avanzadas import multiplicar, dividir

def main():
    a = 10
    b = 5

    print(f"Números: a = {a}, b = {b}")
    print(f"Suma: {sumar(a, b)}")
    print(f"Resta: {restar(a, b)}")
    print(f"Multiplicación: {multiplicar(a, b)}")
    print(f"División: {dividir(a, b)}")

if __name__ == "__main__":
    main()
