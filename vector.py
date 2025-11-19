from math import radians, cos, sin

class Vector:
    def __init__(self, color: str, length: float, angle_deg: float):
        self.color = color
        self.length = length
        self.angle_deg = angle_deg  # у градусах

    def increase(self, times: float):
        """Збільшення довжини"""
        self.length *= times

    def decrease(self, times: float):
        """Зменшення довжини"""
        if times != 0:
            self.length /= times

    def coordinates(self):
        """Переведення з полярних у декартові координати"""
        x = self.length * cos(radians(self.angle_deg))
        y = self.length * sin(radians(self.angle_deg))
        return x, y

    def info(self):
        x, y = self.coordinates()
        return (f"Колір: {self.color}, довжина: {self.length:.2f}, "
                f"кут: {self.angle_deg}°, координати: ({x:.2f}, {y:.2f})")

    def __lt__(self, other):
        """Порівняння за довжиною"""
        return self.length < other.length

    def __eq__(self, other):
        return abs(self.length - other.length) < 1e-6
