######## 1 & 2 zavd
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def idk(self):
#         return f"My name is {self.name} and I am {self.age} years old"

#     def greet(self):
#         print(f"Hello, idk what to say but i am {self.name}!")

# ad = Person("Bohdan", 12)

# print(ad.idk())
# ad.greet()
################################# 3 zavd
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height

# rect = Rectangle(5, 3)
# print("Plosha:", rect.area())
################################### 4 zavd
# class Counter:
#     def __init__(self, value=0):
#         self.value = value

#     def increment(self, amount= 0):
#         self.value += amount

# counter = Counter(5)
# print("Pered zbilshenam", counter.value)
# counter.increment(5)
# print("Pisla increment:", counter.value)
####################################### 5 zavd
# class BankAccount:
#     def __init__(self, balance=0):
#         self.__balance = balance 

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#         else:
#             print("U must dep more then 0 or else we will find u")

#     def get_balance(self):
#         return self.__balance

# account = BankAccount(69)
# print("Bal:", account.get_balance())

# account.deposit(67)
# print("After dep: ", account.get_balance())
########################################### 6 zavd
# class User:
#     def __init__(self, username, password):
#         self.username = username
#         if len(password) < 6:
#             print("Minimal length of password is 6 characters")
#             self.password = "None"
#         else:
#             self.password = password

# user1 = User("Negga", "12345")
# user2 = User("aggeN", "IdkBroBroBro")

# print("User1:", user1.username, "Password:", user1.password)
# print("User2:", user2.username, "Password:", user2.password)
########################################## 7 zavd
# class Animal:
#     def make_sound(self):
#         print("Sound")
# class Dog(Animal):
#     def make_sound(self):
#         super().make_sound()
#         print("Ruff")

# a = Dog()
# a.make_sound()
######################################## 8 zavd
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def idk(self):
#         return f"My name is {self.name} and I am {self.age} years old"

# class Student(Person):
#     def __init__(self, name, age, grade):
#         super().__init__(name, age)
#         self.grade = grade

#     def show_grade(self):
#         return f"{self.name}'s grade is {self.grade}"


# student = Student("Negga", 15, 10)
# print(student.idk())
# print(student.show_grade())
####################################### 9 zavd
# class Cat:
#     def voice(self):
#         print("Meow")
# class Dog:
#     def voice(self):
#         print("Ruff")

# def make_sound(idk):
#     for i in idk:
#         i.voice()

# idk = [Cat(),Dog()]

# make_sound(idk)
################################### 10 zavd
# class Car:
#     count = 0

#     def __init__(self, model):
#         self.model = model
#         Car.count +=1

# c1 = Car("BMW")
# c2 = Car("Toyota")
# c3 = Car("IDK")

# print(f"There re {Car.count} cars created")
################################## 11 zavd
# class Book:
#     def __init__(self, title, pages):
#         self.title = title
#         self.pages = pages

#     def __str__(self):
#         return f"{self.title} has {self.pages} pages"

# book1 = Book("How to goon", 6769)
# print(book1)
################################## 12 zavd
# class Todo:
#     def __init__(self):
#         self.tasks = []

#     def add_task(self, task):
#         self.tasks.append(task)

#     def show_tasks(self):
#         number = 1
#         for task in self.tasks:
#             print(f"{number}. {task}")
#             number += 1


# todo = Todo()
# todo.add_task("Go pooping")
# todo.add_task("Do not go pooping 😭")
# todo.show_tasks()
