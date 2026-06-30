from django.db import models
from accounts.models import User
from internships.models import Internship

class Application(models.Model):

    STATUS_CHOICES = (
        ('applied','Applied'),
        ('shortlisted','Shortlisted'),
        ('rejected','Rejected'),
        ('selected','Selected'),
        ('accepted','Accepted'),
        ('withdrawn','Withdrawn'),
    )

    student = models.ForeignKey(User, on_delete=models.CASCADE)
    internship = models.ForeignKey(Internship, on_delete=models.CASCADE)
    gmail_account = models.EmailField(default='')
    phone_number = models.CharField(max_length=15, default='')
    college = models.CharField(max_length=200, default='')
    degree_cgpa = models.FloatField(default=0.0)
    puc_diploma_percentage = models.FloatField(default=0.0)
    sslc_percentage = models.FloatField(default=0.0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    applied_at = models.DateTimeField(auto_now_add=True)
    rejection_reason = models.TextField(blank=True, null=True)
    offer_deadline = models.DateTimeField(null=True, blank=True)
# Create your models here.
