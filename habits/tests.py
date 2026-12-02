from datetime import time

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase

from habits.models import Habit

User = get_user_model()


class HabitModelTest(TestCase):
    """Тесты для модели Habit (валидаторы)."""

    def setUp(self):
        """Создаём пользователя и базовую привычку для тестов."""
        self.user = User.objects.create_user(
            username="testuser", password="testpass123"
        )
        self.habit = Habit.objects.create(
            user=self.user,
            place="Дом",
            time=time(10, 0),
            action="Выпить воды",
            duration=60,
            periodicity=1,
        )

    def test_habit_creation(self):
        """Проверка создания привычки."""
        self.assertEqual(self.habit.action, "Выпить воды")
        self.assertEqual(self.habit.user, self.user)
        self.assertFalse(self.habit.is_pleasant)

    def test_reward_and_related_habit_together(self):
        """Нельзя одновременно reward и related_habit."""
        pleasant = Habit.objects.create(
            user=self.user,
            place="Дом",
            time=time(11, 0),
            action="Полежать",
            duration=60,
            is_pleasant=True,
        )
        self.habit.related_habit = pleasant
        self.habit.reward = "Шоколадка"
        with self.assertRaises(ValidationError):
            self.habit.full_clean()

    def test_duration_more_than_120(self):
        """duration > 120 — ошибка."""
        self.habit.duration = 200
        with self.assertRaises(ValidationError):
            self.habit.full_clean()

    def test_related_habit_must_be_pleasant(self):
        """В related_habit только приятные привычки."""
        not_pleasant = Habit.objects.create(
            user=self.user,
            place="Дом",
            time=time(12, 0),
            action="Полезная",
            duration=60,
            is_pleasant=False,
        )
        self.habit.related_habit = not_pleasant
        with self.assertRaises(ValidationError):
            self.habit.full_clean()

    def test_pleasant_habit_cannot_have_reward(self):
        """У приятной привычки не может быть reward."""
        pleasant = Habit.objects.create(
            user=self.user,
            place="Дом",
            time=time(13, 0),
            action="Приятная",
            duration=60,
            is_pleasant=True,
        )
        pleasant.reward = "Что-то"
        with self.assertRaises(ValidationError):
            pleasant.full_clean()
