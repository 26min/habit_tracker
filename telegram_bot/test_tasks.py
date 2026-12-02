from datetime import time
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase

from habits.models import Habit
from telegram_bot.models import Profile
from telegram_bot.tasks import send_all_habit_reminders, send_habit_reminder

User = get_user_model()


class TelegramTasksTest(TestCase):
    """Тесты для Celery-задач."""

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser", password="testpass123"
        )
        self.profile = Profile.objects.create(user=self.user, telegram_chat_id="123456")
        self.habit = Habit.objects.create(
            user=self.user,
            place="Дом",
            time=time(10, 0),
            action="Выпить воды",
            duration=60,
            periodicity=1,
        )

    @patch("telegram_bot.tasks.send_telegram_message")
    def test_send_habit_reminder_success(self, mock_send):
        """Успешная отправка напоминания."""
        mock_send.return_value = True
        result = send_habit_reminder(self.habit.id)
        self.assertIn("Отправлено: True", result)
        mock_send.assert_called_once()

    def test_send_habit_reminder_no_habit(self):
        """Привычка не найдена."""
        result = send_habit_reminder(99999)
        self.assertEqual(result, "Привычка не найдена")

    def test_send_habit_reminder_no_chat_id(self):
        """У пользователя нет chat_id."""
        self.profile.telegram_chat_id = ""
        self.profile.save()
        result = send_habit_reminder(self.habit.id)
        self.assertEqual(result, "У пользователя нет chat_id")

    @patch("telegram_bot.tasks.send_habit_reminder.delay")
    def test_send_all_habit_reminders(self, mock_delay):
        """Проверка, что задача отправляет напоминания."""
        # Устанавливаем время привычки = текущее
        from django.utils import timezone

        now = timezone.now()
        self.habit.time = now.time().replace(second=0, microsecond=0)
        self.habit.save()

        result = send_all_habit_reminders()
        self.assertIn("Отправлено напоминаний: 1", result)
        mock_delay.assert_called_once()
