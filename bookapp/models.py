
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class bookmodel(models.Model):
    title=models.CharField(max_length=50)
    author=models.CharField(max_length=50)
    price=models.DecimalField(max_digits=6,decimal_places=2)
    published_date=models.DateField()
    description=models.CharField(max_length=50)

    created_by=models.ForeignKey(User,on_delete=models.CASCADE)

    

