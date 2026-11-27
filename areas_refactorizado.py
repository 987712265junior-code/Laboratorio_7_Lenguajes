PI = 3.1416


# Función para calcular el área del rectángulo
def area_rectangulo(base, altura):
    return base * altura


# Función para calcular el área del círculo
def area_circulo(radio):
    return PI * radio ** 2


# Función para calcular el área del cuadrado
def area_cuadrado(lado):
    return lado ** 2


# Función principal del programa
def main():
    base = 5
    altura = 4
    radio = 3
    lado = 5

    print("Área del rectángulo:", area_rectangulo(base, altura))
    print("Área del círculo:", area_circulo(radio))
    print("Área del cuadrado:", area_cuadrado(lado))


if __name__ == "__main__":
    main()