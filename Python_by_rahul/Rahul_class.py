#calss declaratio n & call method

class Calculator:
    num = 100 #class variable
    #default constructor automatically call
    def __init__(self, a, b): #once object created constructor call first
        print("this is constructor call, automatically when object is created ")
        self.firstnumber = a
        self.seconnumber = b
    def getdata(self):
        print("this is manisha")

    def sum(self):
        return self.firstnumber+ self.seconnumber

obj = Calculator(10, 20 )  #syntex for create object
obj.getdata()
print(obj.num)
print(obj.sum())

obj1 = Calculator(2, 4)
obj1.getdata()
print(obj1.sum())