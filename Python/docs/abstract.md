from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def stop(self):
        pass
    @abstractmethod
    def go(self):
        pass

    def __str__(self):
        return f"This is Vehicle class data"

class Car(Vehicle):
    def go(self):
        pass

c = Car()
print(c)




**Q1. Is the ABC the abstract class?**
Yes, `ABC` (Abstract Base Class) is the abstract class from the `abc` module. When a class inherits from `ABC`, it becomes an abstract base class.

**Q2. I can still create an object though it's inherited from ABC.**
Yes, you can still instantiate `Vehicle` because **simply inheriting from `ABC` doesn't automatically make a class abstract**. To make a class truly abstract (non-instantiable), you need to:

1. **Use the `@abstractmethod` decorator** on at least one method
2. **Actually implement abstract methods** in the class

In your current code:
- You haven't marked any methods with `@abstractmethod`
- Your methods (`stop` and `go`) have concrete implementations (even though they just `pass`)
- So `Vehicle` is technically a concrete class that can be instantiated


**Key points:**
- A class becomes abstract only when it has at least one `@abstractmethod`
- You cannot instantiate a class that has abstract methods
- Subclasses must implement all abstract methods to be concrete
- Your `Vehicle` class was actually concrete despite inheriting from `ABC`

Why abstract classes are less common in Django:
1. Django has its own abstraction patterns:
Abstract base models (using class Meta: abstract = True)

    Mixins for reusable behavior

    Generic views and class-based views

    Form mixins and ModelForm classes