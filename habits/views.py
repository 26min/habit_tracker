from drf_spectacular.utils import extend_schema
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Habit
from .serializers import HabitSerializer


@extend_schema(tags=["Habits"])
class HabitViewSet(viewsets.ModelViewSet):
    """CRUD для привычек пользователя."""

    serializer_class = HabitSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


@extend_schema(tags=["Public Habits"])
class PublicHabitViewSet(viewsets.ReadOnlyModelViewSet):
    """Список публичных привычек (только чтение)."""

    queryset = Habit.objects.filter(is_public=True)
    serializer_class = HabitSerializer
    permission_classes = [IsAuthenticated]
