# yield keyword

def count(num):
    while(num>0):
        yield num
        
        num-=1


for num in count(11):
    print(num)


print(list(count(10)))