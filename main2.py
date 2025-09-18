#parent class 
class Person (object):

    #init is known as the constructer
    def __init__(self, name, Idnumber):
        self.name= name
        self.Idnumber=Idnumber
    def display(self):
        print(self.name)
        print(self.Idnumber)

#child class
class Employee( Person):
    def __init__(self, name, Idnumber ,salary,post):
        self.salary=salary
        self.post= post   
        #invoking the __init__ of the parent class using super keyword
        super().__init__ (name,Idnumber)

#creation of an object variable or an instance 
a = Employee('penguin',20210401,1500,'Intern') 
#calling the function of the class Person usn=ing its instance
a.display()           