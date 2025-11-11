from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    ROLES = (
        ('admin', 'admin'),
        ('user', 'user')
    )

    
    role = models.CharField(max_length=10, choices=ROLES, default='user')
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=30, unique=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', ]
    
    def __str__(self):
        return self.username + " - " + self.role
    
    
    


