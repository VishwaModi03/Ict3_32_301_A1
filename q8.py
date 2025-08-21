# -*- coding: utf-8 -*-
"""
Created on Sat Aug  9 09:36:26 2025

@author: Admin
"""

# listTest=input("Enter Elements Separated by Space:")

# count_dict={}

# for item in listTest:
#     if item in count_dict:
#         count_dict[item] += 1
#     else:
#         count_dict[item] = 1

# print("Element count dictionary:",count_dict)

from collections import Counter

lst = input("Enter elements separated by space: ").split()
count_dict = dict(Counter(lst))
print("Element count dictionary:", count_dict)
