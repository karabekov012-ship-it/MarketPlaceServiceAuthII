from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MaxValueValidator(60),
                                                       MinValueValidator(16)],
                                           null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    STATUS_CHOICES = (
    ('client', 'client'),
    ('owner', 'owner'))
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default='client',)
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.username}, {self.status}'
