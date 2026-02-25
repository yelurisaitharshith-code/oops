#oops syntax
'''class classname():
    name="sai"
    age=27
    place="vij"
    def fname(self):
        print(statements...)
a=classname()
a.fname()'''

#class declaration
'''class details():
    name="sai"
    age=28
    city="vij"
    def display(self):
        print(self.name,self.age,self.city)
a=details()
print(dir(a))
a.display()'''

#object instantiation
'''class Details():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
print(dir(a))
a.data("tharshith",24,"vij")
a.display()
b=Details()
b.data("yst",33,"beng")
b.display()'''

#object initialization
'''class Details():
    #creating a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=Details("vardhan",22,"vij")
a.display()'''

'''class Details():
    def __init__(self):
        self.name=input("name")
        self.age=int(input("age"))
        self.place=input("place")
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
a.display()'''


'''class Details():
    def __init__(self,name,age,place):
        self.name=("name")
        self.age=("age")
        self.place=("place")
    def display(self):
        print(self.name,self.age,self.place)
a=Details(input("name"),int(input("age")),input("place"))
a.display()'''

  
