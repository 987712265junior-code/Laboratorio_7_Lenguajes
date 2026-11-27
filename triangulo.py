from figuras_solid import Figura


class Triangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return (self.base * self.altura) / 2


def main():
    triangulo = Triangulo(6, 4)
    print("Área del triángulo:", triangulo.calcular_area())


if __name__ == "__main__":
    main()