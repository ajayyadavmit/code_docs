
1.	Class definition phase: Python reads and stores everything
2.	Method bodies aren't executed until you actually call the methods
3.	Within a class, methods can reference each other freely (forward/backward)
4.	Class-level code (outside methods) executes immediately when Python sees it
5.	Inside init, you can call any method of the class because by the time init runs, all methods are already defined in the class
This is actually a powerful feature of Python! It allows flexible code organization where methods can call each other regardless of their order in the file.

Class Execution Flow:
python
class MyClass:
    # Step 1: Execute class-level code
    class_var = 10  # ✅ Executes immediately
    print(f"Setting class_var to {class_var}")  # ✅ Executes immediately!
    
    # Step 2: Define methods (but don't execute their bodies)
    def method1(self):
        print(f"class_var is {self.class_var}")  # Just stored
        self.method2()  # Just stored - method2 exists in class namespace
        
    def method2(self):
        print("In method2")  # Just stored
        
    # Step 3: More class-level code
    print("Class definition complete!")  # ✅ Executes immediately!

