# -*- coding: utf-8 -*-
"""
Created on Fri Aug  8 22:35:01 2025

@author: Admin
"""

def display_element_at_even_index(input_string):
    for i in range(len(input_string)):
        if i%2==0:
            print(input_string[i],end="")
    print()
    
string1=input("Enter a String:")

print("Original String:",string1)
# print("Elements at Even Index:",disp1lay_element_at_even_index(string1))
display_element_at_even_index(string1)