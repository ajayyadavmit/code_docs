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
s = Student("sjs",44)
k1 = KmcStudent("ajay", 101)
print(k1, KmcStudent.n)
k2 = KmcStudent("ajay", 101)
print(k2,KmcStudent.n)
k3 = KmcStudent("ajay", 101)
print(k3, KmcStudent.n)


### Method overriding with Parent to Child

class Payment:
    def process(self, amount):
        return f"Processing ${amount}"

class DiscountedPayment(Payment):
    def process(self, amount):
        # Override but still use parent's logic
        discounted = amount * 0.9  # 10% discount
        return f"{super().process(discounted)} (with 10% discount)"

payment = Payment()
discounted = DiscountedPayment()

print(payment.process(100))      # "Processing $100"
print(discounted.process(100))   # "Processing $90 (with 10% discount)"

