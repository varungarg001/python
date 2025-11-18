number=list(range(1,11,1))

print(number)

""" 
 start - 
 stop
 step

"""


# list comprehension

"""

  [expression for item in iterable if condition]
  
"""

# without list comprehension

# lst=[]

# for i in range(1,11):
#     lst.append(i*2)
    
# print(lst)


# list comprehension
b=[x*2 for x in range(1,11) if x%2==0]
print(b)

