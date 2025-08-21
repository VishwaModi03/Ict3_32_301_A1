# -*- coding: utf-8 -*-
"""
Created on Sat Aug  9 11:21:18 2025

@author: Admin
"""

List1 = [10, 20, 30, 40]

reversed_list = []

for i in range(len(List1)-1, -1, -1):
    reversed_list.append(List1[i])

print("Original List:", List1)
print("Reversed List:", reversed_list)

