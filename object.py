class Student:
    def attend_class(self):
        print(f"{self.name} Roll:{self.roll_number},Age:{self.age} is attending the class")

    def submit(self):
        print(f"{self.name} roll:{self.roll_number},Age: {self.age} has submitted the assignment")

student_1 = Student()

student_1.name = 'Amit'
student_1.age = 20
student_1.roll_number ='s123' 

student_1.attend_class()
student_1.submit()

class Dog:
    def __init__(self,name):
        self.name = name

    def eat(self):
        print(f"{self.name} is sleeping")

    def sleep(self):
        print(f"{self.name} is barking. Woof woof!")


class Cat(Dog):
    def __init__(self,name):
        self.name=name

    def meow(self):
        print(f"{self.name} is meowing.Meow!")

Dog1 = Dog("Buddy")
cat1 = Cat("Whiskey")

Dog1.eat()
Dog1.sleep()
cat1.sleep()
cat1.eat()

    # this is the extra line added
