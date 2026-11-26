# -*- coding: utf-8 -*-
"""
Created on Tue Nov 24 09:49:07 2026

@author: pc
"""
# task 1   adadi odd roo az 1 ta 50 
def odd_numbers(start,end):
    result =[]
    for i in range(start, end):
        if i % 2 != 0:
            result.append(i)
    return result              
 
print(odd_numbers(10, 50))

#task2    20 ta 1 roo baraks tuled konad
def reverse_count(start, end):
    result =[]

    for i in range(start , end - 1 , -1):
        
        
        result.append(i)
        
    return result
        
print(reverse_count(20,1))
    

# task 3   haseljame adad az 1 ta 100 roo mahsebeh konad
def sum_range(start,end):
    total =0
    for i in range(start , end=1):
        total += i 
    returan total
print(sum_range(1,100))


# task4  


