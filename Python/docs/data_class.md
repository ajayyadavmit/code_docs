from dataclasses import dataclass

@dataclass
class Book:
    name: str
    price: int
    location: str

    def __str__(self):
        return f"the {self.name} book has cost Rs.{self.price}, printed by {self.location}"

b1 = Book("Nepal",101, "Ktm")
print(b1)
print(repr(b1))
