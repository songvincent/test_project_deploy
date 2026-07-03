from django.conf import settings
from django.db import models
from django.urls import reverse

from core.models import TimeStampedModel


class Article(TimeStampedModel):
    title = models.CharField("标题", max_length=200)
    content = models.TextField("内容")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="articles",
        verbose_name="作者",
    )

    class Meta:
        verbose_name = "文章"
        verbose_name_plural = "文章"
        ordering = ["-updated_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("article-detail", kwargs={"pk": self.pk})
