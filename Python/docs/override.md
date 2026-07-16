Key Characteristics of Overriding:
1. Same Method Name, Different Implementation

class Student:
    def __init__(self, name, address):
        self._name = name 
        self._address = address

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
print(k)
