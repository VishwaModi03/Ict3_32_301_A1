# -*- coding: utf-8 -*-
"""
Created on Sat Aug  9 09:06:11 2025

@author: Admin
"""


list1=[32,11,45,75,12,76,1,98,22,71,77,90]
print("Original List",list1)

print()
print("==================================================================")
print()

element1=list1.pop(4)
print("List After Remove 4th Element:",element1)

print()
print("==================================================================")
print()


list1.insert(1,element1)
print("List After Adding Element at 2nd Position:",list1)

print()
print("==================================================================")
print()

list1.append(element1)
print("List Afet Adding Element at End:",list1)


