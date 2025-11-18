lst_1=[1,4,56]
lst_2=lst_1   # alias change in one value will also reflect in other also

# lst_2[1]="hello world"
# print(lst_2,lst_1)

list3=lst_1.copy()
list3[1]="hello world"

print(list3,lst_1)
