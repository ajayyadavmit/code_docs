3. Django-Style: Class-Based Views Return HttpResponse Object


from django.http import HttpResponse

# Function-based view
def home_view(request):
    return HttpResponse("Hello World")  # Returns HttpResponse OBJECT

# Class-based view
from django.views import View

class HomeView(View):
    def get(self, request):
        return HttpResponse("Hello from class view")  # Returns object
    
    def post(self, request):
        data = request.POST
        return HttpResponse(f"Received: {data}")  # Returns object





4. Django Models - Managers Return QuerySets

from django.db import models

class StudentManager(models.Manager):
    """Custom manager that returns filtered querysets"""
    def get_active_students(self):
        return self.filter(is_active=True)  # Returns QuerySet OBJECT
    
    def get_by_age(self, min_age):
        return self.filter(age__gte=min_age)  # Returns QuerySet OBJECT

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    is_active = models.BooleanField(default=True)
    
    objects = StudentManager()  # Custom manager

# Usage
active_students = Student.objects.get_active_students()  # Returns QuerySet
print(type(active_students))  # <class 'django.db.models.query.QuerySet'>

# QuerySets are objects you can chain methods on
filtered = active_students.filter(age__gt=18).order_by('name')



8. Simple ORM-Style Example

class QuerySet:
    """Simplified Django QuerySet-like class"""
    def __init__(self, model_class):
        self.model_class = model_class
        self._filters = {}
    
    def filter(self, **kwargs):
        self._filters.update(kwargs)
        return self  # Returns SAME object (allows chaining)
    
    def all(self):
        print(f"Fetching {self.model_class} with filters: {self._filters}")
        return []  # Returns list of objects

class Model:
    @classmethod
    def objects(cls):
        return QuerySet(cls)  # Returns QuerySet OBJECT

class Student(Model):
    pass

# Usage
students = Student.objects.filter(age__gt=18).filter(name__startswith='A')
# Student.objects() → returns QuerySet object
# .filter() → returns same QuerySet object (for chaining)
# .all() → returns list


Django uses this pattern extensively:

get_user_model() → returns User class

Model managers → return QuerySet objects

Views → return HttpResponse objects

Forms → return form instances

Returning objects allows method chaining:

python
# Each method returns an object, allowing chaining
Student.objects.filter(age__gt=18).order_by('name').all()
# ↑ returns QuerySet    ↑ returns QuerySet     ↑ returns list


