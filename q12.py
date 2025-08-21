# -*- coding: utf-8 -*-
"""
Created on Sat Aug  9 11:10:12 2025

@author: Admin
"""

num_list=list(map(int,input("Enter list Elements with space separator:").split()))

print("Original list:",num_list)

for num in num_list:
    if num>150:
        print("Loop is Break due to List Element is Greater than 150")
        break
    elif num % 5==0:
        print("Numbers Divisible by 5:",num)
        
