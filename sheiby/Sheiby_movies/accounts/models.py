# models.py
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models


class UserManager(BaseUserManager):
    def create_user(self, username, password=None, **extra_fields):
        if not username:
            raise ValueError('باید username داشته باشه')

        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('user_type', 'SUPERUSER')

        return self.create_user(username, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    USER_TYPE_CHOICES = (
        ('NORMAL', 'Normal User'),
        ('STAFF', 'Staff User'),
        ('SUPERUSER', 'Super User'),
    )

    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(blank=True, null=True)
    mobile = models.CharField(max_length=11, blank=True, null=True)

    shomare_kart = models.CharField(max_length=16, blank=True, null=True)

    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='NORMAL')

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.username

    def save(self, *args, **kwargs):
        # بروزرسانی is_staff و is_superuser بر اساس user_type
        if self.user_type == 'STAFF':
            self.is_staff = True
            self.is_superuser = False
        elif self.user_type == 'SUPERUSER':
            self.is_staff = True
            self.is_superuser = True
        else:  # NORMAL
            self.is_staff = False
            self.is_superuser = False

        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'

