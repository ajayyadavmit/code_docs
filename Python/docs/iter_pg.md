# ITERABLE = A BOOK
# ITERATOR = A BOOKMARK moving through the book

book = ["Chapter 1", "Chapter 2", "Chapter 3"]  # Iterable (the book)
bookmark = iter(book)  # Iterator (bookmark at start)

# Reading with bookmark:
print(next(bookmark))  # "Chapter 1" (move bookmark)
print(next(bookmark))  # "Chapter 2" (move bookmark)  
print(next(bookmark))  # "Chapter 3" (move bookmark)
# print(next(bookmark))  # ERROR! Book finished! (StopIteration)


1. Iterable: "Can be looped over"
python
# ITERABLE = Anything you can use in a FOR loop
iterables = [
    [1, 2, 3],           # List
    (1, 2, 3),           # Tuple  
    {1, 2, 3},           # Set
    "hello",             # String
    {"a": 1, "b": 2},    # Dictionary
    range(5),            # Range
    open("file.txt"),    # File object
    zip([1,2], [3,4]),   # Zip object
]

# All of these work in for loops:
for item in [1, 2, 3]:
    print(item)
2. Iterator: "The thing that does the iterating"
python
# ITERATOR = Object that remembers WHERE it is in iteration

# Convert iterable to iterator
my_list = [10, 20, 30]
iterator = iter(my_list)  # Create iterator from list

print(next(iterator))  # 10 - Get next item
print(next(iterator))  # 20 - Get next item  
print(next(iterator))  # 30 - Get next item
# print(next(iterator))  # StopIteration error - No more items!

5. Check If Something Is Iterable/Iterator:
python
from collections.abc import Iterable, Iterator

def check(obj, name):
    print(f"\n{name}:")
    print(f"  Type: {type(obj)}")
    print(f"  Is Iterable? {isinstance(obj, Iterable)}")
    print(f"  Is Iterator? {isinstance(obj, Iterator)}")
    print(f"  Has __iter__? {hasattr(obj, '__iter__')}")
    print(f"  Has __next__? {hasattr(obj, '__next__')}")

# Test different objects
check([1, 2, 3], "List")
check(iter([1, 2, 3]), "Iterator from list")
check("hello", "String")
check({"a": 1}, "Dictionary")
check(zip([1, 2], [3, 4]), "Zip object")
check(range(3), "Range")
check(open(__file__), "File object")  # Current file

9. Common Patterns:
Pattern 1: One-time processing (use iterator)
python
# Processing large files/data streams
data_stream = iter(huge_dataset)  # Don't load all at once!
process(next(data_stream))
process(next(data_stream))
Pattern 2: Multiple passes (keep iterable)
python
# Need to process same data multiple times
data = [1, 2, 3, 4, 5]

# First pass: sum
total = sum(data)  # Works

# Second pass: average  
average = total / len(data)  # Still works!

# If data were iterator, second use would fail!

class MyIterator:
    def __init__(self, data, name="MyIterator"):
        self.data = data
        self.name = name
        self.index = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        value = self.data[self.index]
        self.index += 1
        return value
    
    def __repr__(self):
        # Show SOME info but not all data
        total = len(self.data)
        remaining = total - self.index
        return f"{self.name}(total={total}, consumed={self.index}, remaining={remaining})"

# Test
data = list(range(100))
it = MyIterator(data, "NumberIterator")

print(it)  # NumberIterator(total=100, consumed=0, remaining=100)
next(it); next(it); next(it)
print(it)  # NumberIterator(total=100, consumed=3, remaining=97)

