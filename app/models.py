from django.db import models
class Student(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    email=models.EmailField(unique=True)
    enrolled_date=models.DateTimeField(auto_now_add=True)
    course=models.CharField(max_length=50,default='B.Tech')
    def __str__(self):
        return self.name
        

