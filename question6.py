# write a program to display data type, memory address and size in bytes

from sys import getsizeof

var1 = int(input("First Number :"))

var2 = "Jay Ganesh"

var3 = [10,20,30]


print("type of var1 :", type(var1))
print("type of var2 :", type(var2))
print("type of var3 :", type(var3))


print("memory address of var1 :", id(var1))
print("memory address of var2 :", id(var2))
print("memory address of var3 :", id(var3))


print("size in bytes var1 :", getsizeof(var1))
print("size in bytes var2 :", getsizeof(var2))
print("size in bytes var3 :", getsizeof(var3))


"""
resposne::

First Number :56
type of var1 : <class 'int'>
type of var2 : <class 'str'>
type of var3 : <class 'list'>

memory address of var1 : 140734569599128
memory address of var2 : 1577103527920
memory address of var3 : 1577099991360

size in bytes var1 : 28
size in bytes var2 : 51
size in bytes var3 : 88
"""