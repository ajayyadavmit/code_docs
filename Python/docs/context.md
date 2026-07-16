
# Context Manager- Multiple Files

``
with (open("js.json", "r") as f1, open("mylog.log") as f2):
    print(f1.read())
    print(f2.readline())
``

# property() signature:
    property(fget=None, fset=None, fdel=None, doc=None)

    # Where:
    # fget - getter function
    # fset - setter function  
    # fdel - deleter function
    # doc - documentation string