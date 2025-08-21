# -*- coding: utf-8 -*-
"""
Created on Sat Aug  9 11:23:12 2025

@author: Admin
"""

def primeNum(start,end):
    
    print(f"Prime Numbers between {start} to {end-1} are:")
    
    for num in range(start,end):
        if num>1:
            is_prime=True
            for i in range(2,int(num**0.5)+1):
                if(num%i)==0:
                    is_prime=False
                    break
            if is_prime:
                print(num,end=" ")
    print()
    
try:
    start_range=int(input("Enter a Starting Range Number:"))
    end_range=int(input("Enter a Ending Range Number:"))
    
    if start_range>=end_range:
        print("Error: The Ending Range Number must be greater than the start Range Number")
    else:
        primeNum(start_range, end_range+1)
except ValueError:
    print("Invalid input. Please Enter Integers for the Range.")
    
    