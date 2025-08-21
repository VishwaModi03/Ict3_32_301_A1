# -*- coding: utf-8 -*-
"""
Created on Sat Aug  2 17:40:55 2025

@author: Admin
"""

n=int(input("Enter a No:"))

for i in range(1,n+1):
    # print(i)
    for j in range(1,i+1):
        print(j,end=" ")
    print()