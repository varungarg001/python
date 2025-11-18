# append method - use to add element at the end of the list

a=[1,2,3]
a.append(4)
# print(a)

# extend - use to add elements from other list to a list

list_1=[1,4,5,60]
list_2=[4,5,6]

list_1.extend(list_2)
# print(list_1)

# 3. insert- use to insert a element a specific index

a.insert(0,"hii codeer")
# print(a)

# 4. remove - use to remove a element from the list

a.remove(1)
# print(a)

# 5. pop - use to remove element from the specific position

poped=a.pop(0)
# print(poped)

# 6. clear - use to delete a all element from the list

a.clear()
# print(a)

# 7. index - use to find the index of an element
a=[1,2,3,1,1]
# print(a.index(1))

# 8. count  - use to count the number of occurence of an element

print(a.count(1))

# 9. sort - use to sort the list

print(f'before sorting {a}')
a.sort()
print(f'afer sorting {a}')

# 10. reverse - use to reverse the list

a.reverse()
print(a)

# 11. copy method
a.copy()

# 12. min and max method

print(max(a))
print(min(a))

# 13. common element

b=[1,5,9,2]

# set function
s1=set(a)
s2=set(b)

s3=s1.intersection(s2)
print(list(s3))


