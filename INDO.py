class A:
    def __init__(self,a):
        self.a = a
    def __lt__ (self , other):
        if(self.a<other.a):
            return "Ob1 is less than ob2"
        else:
            return "Ob2 is less than Ob1"
    def __eq__(self,other):
        if(self.a == other.a):
            return "Both are equal"
        else:
            return 'Not equal'
ob1 = A(2)
ob2 = A(3)
print("passed Values:",ob1.a,ob2)
print(ob1<ob2)
ob3 = A(4)
ob4 = A(4)
print("PASSed VALues : ",ob3.a,ob4.a)
print(ob3 == ob4)