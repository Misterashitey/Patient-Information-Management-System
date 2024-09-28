from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.db import models
from django.utils import timezone


class CustomUserManager(BaseUserManager):
    def _create_user(
            self, email, password, user_ID, first_name, last_name, **extra_fields
    ):
        if not user_ID:
            raise ValueError("The ID field must be set")
        if not email:
            raise ValueError("The Email field must be set")

        email = self.normalize_email(email)
        user = self.model(
            email=email,
            user_ID=user_ID,
            first_name=first_name,
            last_name=last_name,
            **extra_fields,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(
            self,
            email,
            password=None,
            user_ID=None,
            first_name="",
            last_name="",
            **extra_fields,
    ):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(
            email, password, user_ID, first_name, last_name, **extra_fields
        )

    def create_superuser(
            self,
            email,
            password=None,
            user_ID=None,
            first_name="",
            last_name="",
            **extra_fields,
    ):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self._create_user(
            email, password, user_ID, first_name, last_name, **extra_fields
        )


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=False)
    first_name = models.CharField(max_length=225, blank=True, default="")
    last_name = models.CharField(max_length=222, blank=True, default="")
    user_ID = models.CharField(max_length=255, unique=True)

    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)

    date_joined = models.DateTimeField(default=timezone.now)
    last_login = models.DateTimeField(blank=True, null=True)

    objects = CustomUserManager()
    USERNAME_FIELD = "user_ID"
    REQUIRED_FIELDS = ["email", "first_name", "last_name"]

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_short_name(self):
        return self.first_name

    def user_ID_display(self):
        return self.user_ID

    def name_display(self):
        return self.first_name

    def email_display(self):
        return self.email
