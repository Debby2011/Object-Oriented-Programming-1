class Student:
    def __init__(self,name,Age,Grade):#attributes
        self.name=name
        self.Age=Age
        self.Grade=Grade #instance variables
    def intro(self):
        print(f"My name is {self.name}, i am {self.Age}yrs Old, I am in grade {self.Grade}")

student1=Student("Deborah Marie",14,10)
student1.intro()            

student2=Student("Bonface",12,4)
student2.intro()

