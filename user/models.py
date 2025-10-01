from django.db import models
from datetime import timedelta
from rest_framework import status
from django.utils import timezone
from rest_framework.response import Response
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager

class UserManager(BaseUserManager):
    def create_user(self, name, email, password =None, **extra_fields):
        if not email:
            raise Response({"Error Message":"Email is required"}, status=status.HTTP_400_BAD_REQUEST)
        email = self.normalize_email(email)
        user = self.model(email= email, name = name, **extra_fields)
        user.set_password(password)
        user.save(using =self._db)
        return user
    
        
    def create_superuser(self, name, email, password=None, **extra_fields):
        """Create and return a superuser with admin rights."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(name, email, password, **extra_fields)
    



class User(AbstractBaseUser, PermissionsMixin):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True, max_length=255)
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']

    objects = UserManager()

    def __str__(self):
        return self.email
    


class OTP(models.Model):
    user = models.OneToOneField(User, on_delete= models.CASCADE, related_name='otp', null= True, blank= True)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(minutes=5)
        super().save(*args, **kwargs)
    
    def is_expired(self):
        return timezone.now() > self.expires_at
    
    def __str__(self):
        return f"{self.user} - {self.otp}"

        


