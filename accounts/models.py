from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import User



from django.conf import settings
from django.db import models


class UserProfile(models.Model):
    ROLE_USER = 'user'
    ROLE_ADMIN = 'admin'

    ROLE_CHOICES = [
        (ROLE_USER, 'User'),
        (ROLE_ADMIN, 'Admin'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
    )

    nama = models.CharField(max_length=120)
    jurusan = models.CharField(max_length=100)
    tanggal_lahir = models.DateField(blank=True, null=True)
    foto = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=ROLE_USER
    )
    gmail = models.EmailField(unique=True)

    class Meta:
        verbose_name = 'Profil User'
        verbose_name_plural = 'Data Profil User'
        ordering = ['nama', 'id']

    def __str__(self):
        return f'{self.nama} ({self.gmail}) - {self.role}'

    def sync_user_permissions(self):
        is_admin = self.role == self.ROLE_ADMIN
        self.user.email = self.gmail
        self.user.first_name = self.nama[:150]
        self.user.is_staff = is_admin
        self.user.is_superuser = is_admin
        self.user.save(update_fields=[
            'email', 'first_name', 'is_staff', 'is_superuser'
        ])


def get_user_role(user):
    if not getattr(user, 'is_authenticated', False):
        return None

    if user.is_superuser:
        return UserProfile.ROLE_ADMIN

    profile = getattr(user, 'profile', None)
    if profile is not None:
        return profile.role

    return UserProfile.ROLE_USER
