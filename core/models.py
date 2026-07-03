from django.conf import settings
from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        abstract = True


class AuditLog(models.Model):
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        verbose_name="操作者",
    )
    action = models.CharField("操作", max_length=120)
    target_type = models.CharField("目标类型", max_length=120)
    target_id = models.CharField("目标 ID", max_length=120, blank=True)
    ip_address = models.GenericIPAddressField("IP 地址", null=True, blank=True)
    metadata = models.JSONField("元数据", default=dict, blank=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "审计日志"
        verbose_name_plural = "审计日志"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.actor} {self.action} {self.target_type}:{self.target_id}"
