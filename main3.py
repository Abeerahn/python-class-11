#Abstraction 
#import necessary packages 
from abc import ABC, abstractmethod
#create a base class
class Animal (ABC ):
    #abstract method 
    #should be implemented by all sub-classes
    def move(self):
           pass
        #sub classes
class human (Animal):
            def move(self):
                print("I can walk and run")
class snake (Animal):
            def move(self):
                print("I can crawl")
class dog (Animal):
            def move(self):
                print("I can bark")
#driver code
R=human()
R.move
A=snake()
A.move
P=dog()
P.move

