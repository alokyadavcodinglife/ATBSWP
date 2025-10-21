class Dog:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sit(self):
        print(f"{self.name} is now sitting.")

    def roll_over(self):
        print(f"{self.name} rolled over!")

class SuperCar:

    def __init__(self, name, age, milage, value):
        self.name = name
        self.age = age
        self.milage = milage
        self.value = value
    
    def milagePerY(self):
        print(f'The supercar {self.name} has traveled on average {int(self.milage/self.age)} per year of its {self.age} lifespan')
    
    def calculated_Value(self):
        print(f'The supercar {self.name} is worth {(self.value ** self.age) - ((self.value * 0.015) ** self.age)} dollars. Which is {self.value - ((self.value ** self.age) - ((self.value * 0.15) ** self.age))} less than market price')



myCar = SuperCar('Mercedies Benz', 2, 2100, 500000)

myCar.milagePerY()


myCar.calculated_Value()


Dog('Billy', 15).sit()