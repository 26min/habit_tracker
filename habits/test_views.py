from datetime import time

from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient

from habits.models import Habit

User = get_user_model()


class HabitViewSetTest(TestCase):
    """Тесты для эндпоинтов привычек."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username="testuser", password="testpass123"
        )
        self.other_user = User.objects.create_user(
            username="other", password="testpass123"
        )
        self.client.force_authenticate(user=self.user)

        self.habit = Habit.objects.create(
            user=self.user,
            place="Дом",
            time=time(10, 0),
            action="Выпить воды",
            duration=60,
            periodicity=1,
        )
        self.other_habit = Habit.objects.create(
            user=self.other_user,
            place="Офис",
            time=time(11, 0),
            action="Размяться",
            duration=60,
            periodicity=1,
        )

    def test_list_habits_only_own(self):
        """Пользователь видит только свои привычки."""
        response = self.client.get("/api/habits/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 1)
        self.assertEqual(response.data["results"][0]["id"], self.habit.id)

    def test_create_habit(self):
        """Создание привычки."""
        data = {
            "place": "Парк",
            "time": "12:00:00",
            "action": "Погулять",
            "duration": 60,
            "periodicity": 1,
        }
        response = self.client.post("/api/habits/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["user"], self.user.id)

    def test_update_own_habit(self):
        """Обновление своей привычки."""
        data = {"action": "Новое действие"}
        response = self.client.patch(f"/api/habits/{self.habit.id}/", data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_cannot_update_other_habit(self):
        """Нельзя обновить чужую привычку."""
        data = {"action": "Взлом"}
        response = self.client.patch(f"/api/habits/{self.other_habit.id}/", data)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_public_habits_list(self):
        """Публичные привычки видны всем."""
        self.other_habit.is_public = True
        self.other_habit.save()
        response = self.client.get("/api/public-habits/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 1)

    def test_unauthorized_access(self):
        """Без авторизации — 403."""
        self.client.force_authenticate(user=None)
        response = self.client.get("/api/habits/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_cannot_delete_other_habit(self):
        """Нельзя удалить чужую привычку."""
        response = self.client.delete(f"/api/habits/{self.other_habit.id}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_public_habit_detail(self):
        """Публичная привычка доступна по id."""
        self.other_habit.is_public = True
        self.other_habit.save()
        response = self.client.get(f"/api/public-habits/{self.other_habit.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
