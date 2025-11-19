from vector import Vector

class ObjectFactory:
    @staticmethod
    def create_vector():
        color = input("Введіть колір вектора: ")
        length = float(input("Введіть довжину вектора: "))
        angle = float(input("Введіть кут у градусах: "))
        return Vector(color, length, angle)
