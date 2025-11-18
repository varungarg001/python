# class Car():  #wihtout constructor
#     def set_details(self,name,brand):
#         self.brand=brand
#         self.name=name
        
# car1=Car()

# car1.set_details('volvo','tesla')
 
# print(car1.name,car1.brand)

class Car():
    def __init__(self,name,brand):   # constructor
        self.brand=brand
        self.name=name
        

car1=Car('volvo','tesla')

print(car1.name,car1.brand)

class Student():
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
        

student1=Student('varun',21,90)
student2=Student('nishchal',22,90)

print(student1.name,student1.age)
print(student2.name,student2.age)
