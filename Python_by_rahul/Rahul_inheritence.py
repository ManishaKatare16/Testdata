from Rahul_class import Calculator


class Child(Calculator):
    num2 = 200

    def __init__(self):
        Calculator.__init__(self, 2, 3)

    def getcompletedata(self):
        return self.num2+self.num +self.sum()

child1 = Child()
print(child1.getcompletedata())