i=1

while(i<=5):
    print(i,end=" ")
    i+=1
    

print()


a=[1,22,3,4,5]
for i in a:
    print(i,end=" ")


# infinite loop

# while True:
#     # code

"""
range(start,stop,step)

"""

a=range(1,10,1)
a=list(a)
print(a)


for i in range(0,24,1):
    for j in range(0,60,1):
        for k in range(0,60,1):
            print(f'{i}:{j}:{k}')