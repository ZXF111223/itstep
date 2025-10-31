import random

class Cat:
    def __init__(self, name):
        self.name = name
        self.energy = 100
        self.hungry = 50
        self.alive = True

    def eat(self):
        print("Їсть")
        self.hungry += 20
        self.energy -= 10

    def sleep(self):
        print("Спить")
        self.energy += 20
        self.hungry -= 10

    def live_year(self, year):
        print(f"Рік {year}: енергія={self.energy}, голод={self.hungry}")
        if self.hungry < 70:
            self.eat()
        elif self.energy < 30:
            self.sleep()
        else:
            random.choice([self.sleep, self.eat])()

    def live_life(self):
        for year in range(1, 20):
            if not self.alive:
                break
            self.live_year(year)
        print("Котик прожив життя!")

cat = Cat("Лоренцо")
cat.live_life()
