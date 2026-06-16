# Q1- BankAccount class

class BankAccount:
    def __init__(self):
        self.__balance = 10000

    def deposit(self, amount):
        self.__balance += amount
        print("balance after deposit:", self.__balance)

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance = self.__balance - amount
            print("balance after withdraw:", self.__balance)

    def get_balance(self):
        print("current balance is", self.__balance)

acc1 = BankAccount()
acc1.deposit(5000)
acc1.withdraw(2000)
acc1.get_balance()

acc2 = BankAccount()
acc2.deposit(1000)
acc2.withdraw(20000)
acc2.get_balance()


# Q2 Inheritance School System

class Person:
    def walk(self):
     print("person is walking")

    def talk(self):
        print("person is talking")

class Teacher(Person):
    def teach(self):
        print("teacher is teaching")

class Student(Person):
    def study(self):
        print("student is studying")

m = Teacher()
m.walk()
m.talk()
m.teach()

v = Student()
v.walk()
v.talk()
v.study()


# Q3 --  Abstract class Payment

from abc import ABC, abstractmethod
import json

class Payment(ABC):
    def pay(self):
        pass
    def receipt(self):
        pass

class GPay(Payment):
    def pay(self):
        print("paid using gpay")

    def receipt(self):
        print("gpay receipt done")

class creditCard(Payment):
    def pay(self):
        print("paid using credit card")

    def receipt(self):
        print("credit card receipt done")

g = GPay()
g.pay()
g.receipt()

cc = CreditCard()
cc.pay()
cc.receipt()



# Q4  Student Registration

class InvalidAgeError(Exception):
    pass

class InvalidMarksError(Exception):
    pass
 
try:
    name = input("enter name: ")
    age = int(input("enter age: "))
    marks = int(input("enter marks: "))

    if age < 15:
        raise InvalidAgeError("age is too low")
    
    if marks < 0 or marks > 100:
     raise InvalidMarksError("marks not valid")
    
    print("Student registered successfully!")

except InvalidAgeError as v:
    print("age error:", v)

finally:
    print("registration done")


# Q5 File Reader

try:
    filename = input("enter filename: ")
    f = open(filename, 'r')
    lines = f.readlines()
    f.close()

    if len(lines) == 0:
        print("File is empty!")
    else:
        print("total lines:", len(lines))

except FileNotFoundError:
    print("File does not exist!")

finally:
    print("Operation complete!")



# Q6 - List and Tuple

cities = ["Bhopal", "Delhi", "Bangalore", "Betul", "Hyderabad", "Pune", "Kolkata", "Jaipur"]

print(cities[0:4])
print(cities[4:8])

cities.append("Indore")
cities.remove("Bhopal")

cities_tuple = tuple(cities)
print(cities_tuple)


# Q7 = Set and Dictionary

students_set = {"Zeeshan", "dikesh", "sourabh", "Rehman", "zeeshan", "dikesh"}
print(students_set)

students_set.add("Vipin")
students_set.add("vashudha")
print(students_set)

student_marks = {
    "Zeeshan": 82,
    "dikesh": 65,
    "sourabh": 55,
    "Rehman": 91
}

for name, marks in student_marks.items():
    if marks >= 75:
        print(name, "Distinction")
    elif marks >= 60:
        print(name, "Pass")
    else:
        print(name, "Fail")




# Q9 = JSON Student Database
import requests

students_data = [
    {"name": "ankit", "age": 20, "city": "Mumbai", "course": "Btech", "marks": 85},
    {"name": "ayush", "age": 19, "city": "Delhi", "course": "Mtech", "marks": 65},
    {"name": "rehman", "age": 21, "city": "Indore", "course": "BBA", "marks": 55},
    {"name": "sourbh", "age": 20, "city": "Pune", "course": "BCA", "marks": 90},
]

with open("students.json", "w") as f:
json.dump(students_data, f, indent=4)

with open("students.json", "r") as f:
    data = json.load(f)

for s in data:
    if s["marks"] > 70:
        print(s["name"], s["marks"])

print("total students: 4")