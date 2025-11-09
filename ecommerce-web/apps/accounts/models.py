from django.db import models
from django.conf import settings
from django.contrib.auth.models import User
from apps.core.models import TimeStampedModel


class UserProfile(TimeStampedModel):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name='User'
    )
    phone = models.CharField(max_length=20, blank=True, verbose_name='Phone')
    address = models.TextField(blank=True, verbose_name='Address')
    city = models.CharField(max_length=100, blank=True, verbose_name='City')
    state = models.CharField(max_length=100, blank=True, verbose_name='State/Province')
    postal_code = models.CharField(max_length=20, blank=True, verbose_name='Postal code')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='Avatar')

    class Meta:
        verbose_name = 'User profile'
        verbose_name_plural = 'User profiles'

    def __str__(self):
        return f'Profile of {self.user.username}'
