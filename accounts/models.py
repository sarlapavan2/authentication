from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
import random

class Customer(AbstractUser):

    username = None
    name = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
  

    def __str__(self):
        return self.email
    
class OTP(models.Model):
    user = models.ForeignKey(Customer, on_delete=models.CASCADE)
    otp_code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    attempts = models.IntegerField(default=0)

    def is_expired(self):
        return timezone.now() > self.expires_at 
    
    def __str__(self):
        return self.otp_code
    
    @staticmethod
    def generate_otp():
        return str(random.randint(100000, 999999))


