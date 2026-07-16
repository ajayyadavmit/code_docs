import pickle
import json

# Object that JSON can't save
class Student:
    def __init__(self, name):
        self.name = name
        self.greet = lambda: f"Hello {self.name}!"  # Lambda
    
    def study(self):
        return f"{self.name} is studying"

# Create instance
student = Student("Ram")

# ✅ PICKLE WORKS
with open("student.pkl", "wb") as f:
    pickle.dump(student, f)

with open("student.pkl", "rb") as f:
    loaded_student = pickle.load(f)
    print(loaded_student.name)        # Ram
    print(loaded_student.greet())     # Hello Ram!
    print(loaded_student.study())     # Ram is studying

# ❌ JSON FAILS
try:
    json.dumps(student)  # ❌ ERROR!
except TypeError:
    print("JSON cannot save Student object!")