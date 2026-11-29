from Point import Point


# Problem 3: Rectangle.py
class Rectangle:
    def __init__(self, p, q):
        assert (
            isinstance(p, Point)
            and isinstance(q, Point)
            and p.x <= q.x
            and p.y <= q.y
        ), "Bad input!"

        self.p = p
        self.q = q

    def __str__(self):
        return f"(p=({self.p.x}, {self.p.y}), q=({self.q.x}, {self.q.y}))"

    def get_width(self):
        return self.q.x - self.p.x

    def get_height(self):
        return self.q.y - self.p.y

    def perimeter(self):
        return 2 * (self.get_width() + self.get_height())

    def area(self):
        return self.get_width() * self.get_height()

    def contains(self, pt):
        assert isinstance(pt, Point), "Bad Input!"

        return (
            self.p.x <= pt.x <= self.q.x
            and self.p.y <= pt.y <= self.q.y
        )


# Problems 4 and 5: ScubaTank.py and transfer_air()
class ScubaTank:
    def __init__(self, label, bar):
        self.label = label
        self.__bar = bar

    def get_bar(self):
        return self.__bar

    def set_bar(self, bar):
        if 0 <= bar <= 300:
            self.__bar = bar
        else:
            print("Invalid pressure.")

    def fill(self, amount):
        if amount > 0:
            self.__bar += amount
        else:
            print("Invalid amount.")

    def release(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount > self.__bar:
            print("Not enough air.")
        else:
            self.__bar -= amount

    def __str__(self):
        return f"Tank {self.label}: {self.__bar} bar"


def transfer_air(source, target, amount):
    old_pressure = source.get_bar()

    source.release(amount)

    new_pressure = source.get_bar()

    if amount > 0 and old_pressure - new_pressure == amount:
        target.fill(amount)


# Problem 6: Airlock.py
class Airlock:
    def __init__(self, code):
        self.code = code
        self.__sealed = False

    def is_sealed(self):
        return self.__sealed

    def __lock_bolts(self):
        print("Bolts locked.")

    def __unlock_bolts(self):
        print("Bolts unlocked.")

    def seal(self):
        if self.__sealed:
            print("Already sealed.")
        else:
            self.__lock_bolts()
            self.__sealed = True
            print("Airlock sealed.")

    def unseal(self):
        if not self.__sealed:
            print("Already open.")
        else:
            self.__unlock_bolts()
            self.__sealed = False
            print("Airlock open.")

    def __str__(self):
        if self.__sealed:
            return f"Airlock {self.code}: sealed"
        else:
            return f"Airlock {self.code}: open"
