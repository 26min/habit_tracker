from django.conf import settings
from django.db import models


class Profile(models.Model):
    """Профиль пользователя с Telegram chat_id."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    telegram_chat_id = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Telegram chat_id",
    )

    def __str__(self):
        return f"{self.user.username}: {self.telegram_chat_id}"
