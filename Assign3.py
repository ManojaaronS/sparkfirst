#Operator Overloading
import math
class Circle:
    def __init__(self, radius):
        self.__radius = radius

    def setRadius(self, radius):
        self.__radius = radius

    def getRadius(self):
        return self.__radius

    def area(self):
        return math.pi * self.__radius ** 2
    def __add__(self, cricle_object):
        return Circle(self.__radius + cricle_object.__radius)
    def __lt__(self, cricle_object):
        return (self.__radius < cricle_object.__radius)
    def __gt__(self, cricle_object):
        return (self.__radius > cricle_object.__radius)
    def __str__(self):\
        return "Circle area " + str(self.area())

c1 = Circle(2)
c2 = Circle(3)
c3 = c1 + c2

print(c1.getRadius())
print(c2.getRadius())
print(c3.getRadius())

print(c1 < c2)
print(c1 > c2)

print(str(c1))


# # Decorators
# def decorator_X(func):
#     def wrapper_func():
#         print('X' * 20)
#         func()
#         print('X' * 20)
#     return wrapper_func
#
# def decorator_Y(func):
#     def wrapper_func():
#         print('Y' * 20)
#         func()
#         print('Y' * 20)
#     return wrapper_func
# @decorator_Y
# @decorator_X
# def say_hello():
#     print("Hello World")
# say_hello()
#
# from time import time
# def timing(func):
#     def wrapper_func(*args, **kwargs):
#         start = time()
#         print("Start time:" ,start)
#         result = func(*args, **kwargs)
#         end = time()
#         print("End time:" ,end)
#         print('Elasped time:  ()'. format(end - start))
#         return result
#     return wrapper_func
#
# @timing
# def my_func(num):
#     sum = 0
#     for i in range( num + 1):
#         sum += i
#     return sum
#
# print()
# print(my_func(20000))



# # Closure & nested function
# def pop(list):
#     def get_last_item(my_list):
#         return my_list[len(list) - 1]
#
#     list.remove(get_last_item(list))
#     return list
# print()
# print("Closure function")
# a = [1,2,3,4,6]
# print(pop(a))
# print(pop(a))
# print(pop(a))
#
# def outerFunction(text):
#     def innerFunction():
#         print(text)
#     return innerFunction
# print()
# print("Nested function")
# a = outerFunction("Hello")
# del outerFunction
# a()
#
# def nth_power(exponent):
#     def pow_of(base):
#         return pow(base, exponent)
#     return pow_of
#
# print()
# square = nth_power(2)
# print(square(2))
# print(square(3))
# print(square(4))
# print(square(5))
# cube = nth_power(3)
# print(cube(2))
# print(cube(3))
# print(cube(4))
# print(cube(5))


# # Lambda
# from functools import reduce
# from itertools import product
#
# double = lambda x : x * 2
# add = lambda x, y: x + y
# product = lambda x,y , z : x * y * z
#
# print(double(10))
# print(add(10,20))
# print(product(10, 20, 30))
#
# my_list = [2,5,8,10,9,3]
# my_list2 = [1,4,7,8,5,1]
#
# a = map(lambda x : x * 2, my_list)
# print(list(a))
#
# b = map(lambda x,y : x + y, my_list, my_list2)
# print(list(b))
#
# c = map(lambda x : x % 2 == 0, my_list)
# print(list(c))
#
# d = filter(lambda x : True if x >= 5 else False, my_list)
# print(list(d))
#
# e = reduce(lambda  x , y : x + y, my_list)
# print(e)

# # Command line arguments
# import argparse
#
# if __name__ == '__main__':
#     parser = argparse.ArgumentParser(
#         description="My math script"
#     )
#
#     parser.add_argument('num1', help="Number 1", type=float)
#     parser.add_argument('num2', help="Number 2", type=float)
#     parser.add_argument('operation', help="provide operator")
#
#     args = parser.parse_args()
#     print(args)
#     result = None
#     if args.operation == '+':
#         result = args.num1 + args.num2
#     if args.operation == '-':
#         result = args.num1 - args.num2
#     if args.operation == '*':
#         result = args.num1 * args.num2
#     if args.operation == 'pow':
#         result = pow(args.num1, args.num2)
#     print("Result: " ,result)
#


# #Generators
# def list_generator(list):
#     for i in list:
#         yield i
# a = [1,4,2,8,5,6]
# mylist = list_generator(a)
# print(next(mylist))
# print(next(mylist))
# print(next(mylist))
# print(next(mylist))
# print(next(mylist))
# print(next(mylist))
# print(next(mylist))
# print(next(mylist))
#



# #Iterators
# class Listiterator:
#
#     def __init__(self, lis):
#         self.__lis = lis
#         self.__index = -1
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         self.__index += 1
#         if self.__index == len(self.__lis):
#             raise StopIteration
#         return self.__lis[self.__index]
# a = [1,4,2,8,5,6]
# mylist = Listiterator(a)
# it = iter(mylist)
#
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
#


# # __name__
# import Assign1
#
# print(Assign1.add(7,4))



# # Try, Except, else , Finally
#
# result = None
# a = float(input('number 1 : '))
# b = float(input('number 2 : '))
#
# try:
#     result = a / b
# except ZeroDivisionError as e:
#     print("ZeroDivisionError =: " , type(e))
# except TypeError as e:
#     print("TypeError =: " , type(e))
# else:
#     print(" -- Else --")
# finally:
#     print(" -- Finally --")
#
# print('Result = ' , result)
# print("End")





# # Absturct Class
# from abc import ABC, abstractmethod
# from multiprocessing.util import sub_debug
#
# class Shape(ABC):
#     @abstractmethod
#     def area(self): pass
#
#     @abstractmethod
#     def perimeter(self): pass
#
# class Square(Shape):
#     def __init__(self, side):
#         self.__side = side
#     def area(self):
#         return self.__side * self.__side
#     def perimeter(self):
#         return 4 * self.__side
#
# sq = Square(5)
# print(sq.area())
# print(sq.perimeter())







# # Composition----------------------
# class Salary:
#     def __init__(self, pay, bouns):
#         self.pay = pay
#         self.bouns = bouns
#
#     def annual_salary(self):
#         return (self.pay * 12) + self.bouns
#
# class Employee:
#     def __init__(self, name, age, pay, bouns):
#         self.name = name
#         self.age = age
#         self.obj_salary = Salary(pay, bouns);
#
#     def total_salary(self):
#         return self.obj_salary.annual_salary()
#
# emp = Employee('Tom', 25, 15000, 12000)
# print("Composition" ,emp.total_salary())
#
# # Aggregation------------------------
# class Salary:
#     def __init__(self, pay, bouns):
#         self.pay = pay
#         self.bouns = bouns
#
#     def annual_salary(self):
#         return (self.pay * 12) + self.bouns
#
# class Employee:
#     def __init__(self, name, age, salary):
#         self.name = name
#         self.age = age
#         self.obj_salary = salary;
#
#     def total_salary(self):
#         return self.obj_salary.annual_salary()
#
# salary = Salary(15000, 10000)
# emp = Employee('Tom', 25, salary)
# print("Aggregation:" , emp.total_salary())







#------------------------------------------------
# Super Class
#class Parent:
#    def __init__(self,name):
#        print("Parent __init__", name)
#class Parent2:
#    def __init__(self,name):
#        print("Parent2 __init__", name)
#class Child(Parent, Parent2):
#    def __init__(self):
#        print("Child __init__")
#        super().__init__('max')
#        Parent2.__init__(self, 'tom')
#ch = Child()


#------------------------------------------------
# Inheritance & Access Modifiers

# class Polygon:
#     __width = None
#     __height = None
#
#     def set_values(self, width, height):
#         self.__width = width
#         self.__height = height
#     def get_width(self):
#         return self.__width
#     def get_height(self):
#         return self.__height
#
# class rectangle(Polygon):
#     def area(self):
#         return self.get_width() * self.get_height()
#
# class triangle(Polygon):
#     def area(self):
#         return self.get_width() * self.get_height() / 2
#
# rect = rectangle()
# tri = triangle()
# rect.set_values(50,40)
# tri.set_values(50, 40)
# print(rect.area())
# print(tri.area())