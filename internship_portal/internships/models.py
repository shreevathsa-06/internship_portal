from django.db import models
from accounts.models import User

class Internship(models.Model):
    company = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    stipend = models.IntegerField()
    location = models.CharField(max_length=200)
    deadline = models.DateField()
    min_cgpa = models.FloatField(default=0.0)
    min_puc_diploma_percentage = models.FloatField(default=0.0)
    min_sslc_percentage = models.FloatField(default=0.0)
# Create your models here.
