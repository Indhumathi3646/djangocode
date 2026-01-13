from django.db import models

# Create your models here.
class formdata(models.Model):
     name=models.CharField(max_length=20)
     age=models.IntegerField()
     published=models.BooleanField(default=False)
     date=models.DateTimeField(auto_now_add=True)

     def __str__(self):
          return self.name