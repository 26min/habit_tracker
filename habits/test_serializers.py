from datetime import time

from django.contrib.auth import get_user_model
from django.test import TestCase

from habits.models import Habit
from habits.serializers import HabitSerializer

User = get_user_model()


class HabitSerializerTest(TestCase):
    """Тесты для сериализатора HabitSerializer."""

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser", password="testpass123"
        )

    def test_serializer_valid_data(self):
        """Валидные данные проходят."""
        data = {
            "place": "Дом",
            "time": "10:00:00",
            "action": "Выпить воды",
            "duration": 60,
            "periodicity": 1,
        }
        serializer = HabitSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_serializer_duration_too_long(self):
        """duration > 120 — ошибка."""
        data = {
            "place": "Дом",
            "time": "10:00:00",
            "action": "Выпить воды",
            "duration": 200,
            "periodicity": 1,
        }
        serializer = HabitSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("duration", serializer.errors)

    def test_serializer_reward_and_related_habit(self):
        """Нельзя одновременно reward и related_habit."""
        pleasant = Habit.objects.create(
            user=self.user,
            place="Дом",
            time=time(11, 0),
            action="Приятная",
            duration=60,
            is_pleasant=True,
        )
        data = {
            "place": "Дом",
            "time": "10:00:00",
            "action": "Полезная",
            "duration": 60,
            "periodicity": 1,
            "reward": "Шоколадка",
            "related_habit": pleasant.id,
        }
        serializer = HabitSerializer(data=data)
        self.assertFalse(serializer.is_valid())
