class students:
    def __init__(self, name, age, rank):
        self.name = name
        self.age = age
        self.rank = rank
    def showstudent(self):
        print(f"Hello my name is {self.name}, I am {self.age} years old and my rank is {self.rank}.")

Daksh = students("Daksh", 12, 2)
Daksh.showstudent()

Advaith = students("Advaith", 12, 1)
Advaith.showstudent()

Liam = students("Liam", 13, 4)
Liam.showstudent()

Leo = students("Leo", 13, 3)
Leo.showstudent()

Aidar = students("Aidar", 12, 5)
Aidar.showstudent()

print(Aidar.name)