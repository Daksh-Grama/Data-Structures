# class Animal:
#     def eat(self):
#         print("Animal is eating")

#     def sleep(self):
#         print("Animal is sleeping")

# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")

# d = Dog()
# d.eat()
# d.sleep()
# d.bark()
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee name : ", self.name)
        print("Salary : ", self.salary)



class Manager(Employee):
    def manage_team(self):
        print(self.name, " is managing the team.")

class Accountant(Employee):
    def check_accounts(self):
        print(self.name, "is an accountant to manage financial details.")



Daksh = Manager("Daksh", 10000000000000000000000000000000000000000000000000000000000)
Daksh.manage_team()
Daksh.display()

       
        
