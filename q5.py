# -*- coding: utf-8 -*-
"""
Created on Fri Aug  8 22:49:19 2025

@author: Admin
"""

list1=[10,40,324,52,62,67,123,16]
list2=[55,75,32,77,86,98,22,96,7,32,89]

print(list1)
print(list2)
combine_list=[]

combine_list.extend(list1[1::2])
combine_list.extend(list2[0::2])
print(combine_list)


