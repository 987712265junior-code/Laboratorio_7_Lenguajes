def calcular_area_rectangulo(base, altura):
    return base * altura


def calcular_area_circulo(radio):
    return 3.1416 * radio ** 2


def calcular_area_cuadrado(lado):
    return lado ** 2


def main():
    print("Área del rectángulo:", calcular_area_rectangulo(5, 4))
    print("Área del círculo:", calcular_area_circulo(3))
    print("Área del cuadrado:", calcular_area_cuadrado(5))


if __name__ == "__main__":
    main()