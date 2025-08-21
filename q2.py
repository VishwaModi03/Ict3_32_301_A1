# -*- coding: utf-8 -*-
"""
Created on Fri Aug  8 22:25:35 2025

@author: Admin
"""

previous_num=0

n=int(input("Enter a Number:"))

for current_num in range(1,n+1):
    sum=current_num+previous_num
    print(f"Current Number:{current_num} & Previous Number:{previous_num},Sum:{sum}")
    previous_num=current_num