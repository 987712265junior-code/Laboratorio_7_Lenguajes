from abc import ABC, abstractmethod


class Figura(ABC):
    @abstractmethod
    def calcular_area(self):
        pass


class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura


class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        return self.lado ** 2


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return 3.1416 * self.radio ** 2


def main():
    figuras = [Rectangulo(5, 4), Cuadrado(5), Circulo(3)]

    for figura in figuras:
        print("Área:", figura.calcular_area())


if __name__ == "__main__":
    main()