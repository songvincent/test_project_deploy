from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    display_name = models.CharField("显示名称", max_length=150, blank=True)
    phone = models.CharField("手机号", max_length=32, blank=True)
    department = models.CharField("部门", max_length=150, blank=True)

    class Meta:
        verbose_name = "用户"
        verbose_name_plural = "用户"

    def __str__(self):
        return self.display_name or self.username
