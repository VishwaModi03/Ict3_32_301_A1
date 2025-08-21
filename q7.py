# -*- coding: utf-8 -*-
"""
Created on Sat Aug  9 09:26:53 2025

@author: Admin
"""

try:
    original_list=list(map(int,input("Enter numbers separated by space:").split()))
    
    if(len(original_list)%3 !=0):
        raise ValueError("List length is not divisible by 3. Cannot create equal chunks")
    
    chunks_size=len(original_list)//3
    
    chunk1=original_list[0:chunks_size]
    chunk2=original_list[chunks_size:2*chunks_size]
    chunk3=original_list[2*chunks_size:]
    
    chunk1.reverse()
    chunk2=chunk2[::-1]
    chunk3.reverse()
    
    reversed_combined_list=chunk1+chunk2+chunk3
    
    print(f"Original list: {original_list}")
    print(f"Reversed Chunk 1: {chunk1}")
    print(f"Reversed Chunk 2: {chunk2}")
    print(f"Reversed Chunk 3: {chunk3}")
    print(f"Combined Reversed List: {reversed_combined_list}")
   
except ValueError as ve:
    print("Error:", ve)

except Exception as e:
    print("An unexpected error occurred:", e)