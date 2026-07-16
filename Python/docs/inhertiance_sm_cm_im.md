2. Super().init() Arguments
Yes, you MUST pass arguments to super().__init__() if the parent class requires them!

Correct Approaches:
Option 1: Child class requires same arguments

python
class KmcStudent(Student):
    def __init__(self, name, address, student_id):  # Same + extra args
        super().__init__(name, address)  # Pass required args to parent
        self.student_id = student_id  # New attribute

# Usage: Must provide all arguments
s = KmcStudent("John", "NYC", "KMC001")

############

class Student:
    n = 0
    def __init__(self, name, address):
        self._name = name 
        self._address = address
        Student.number()
    @staticmethod
    def fees(month, balance):
        return month*balance
    @classmethod
    def number(cls):
        cls.n = cls.n+1
        return cls.n
        
    def __str__(self):
        return (f" the student name: {self._name} has address: {self._address}")

class KmcStudent(Student):
    def __init__(self, name, address, country="NP"):
        super().__init__(name, address)
        self._country = country

    def __str__(self):
        return f"{super().__str__()} belongs to country: {self._country}"
    @property
    def read_data(self):
        print(self._name, self._address)

    @read_data.setter
    def read_data(self, name, address):
        self._name =  name 
        self._address = address 

k = KmcStudent("ajay", 101)

print(k.__dict__)

k._name = "ram"
k._address = 202
print(k.__dict__)
print(k, k.fees(2,24), KmcStudent.n)
k1 = KmcStudent("ajay", 101)
print(k1, KmcStudent.n)
k2 = KmcStudent("ajay", 101)
print(k2,KmcStudent.n)
k3 = KmcStudent("ajay", 101)
print(k3, KmcStudent.n)


