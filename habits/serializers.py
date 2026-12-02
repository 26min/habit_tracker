from rest_framework import serializers

from .models import Habit


class HabitSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Habit."""

    class Meta:
        model = Habit
        fields = [
            "id",
            "user",
            "place",
            "time",
            "action",
            "is_pleasant",
            "related_habit",
            "periodicity",
            "reward",
            "duration",
            "is_public",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "user", "created_at", "updated_at"]

    def validate(self, data):
        """Валидация на уровне сериализатора (для API)."""
        # 1. Нельзя одновременно reward и related_habit
        if data.get("reward") and data.get("related_habit"):
            raise serializers.ValidationError(
                "Нельзя одновременно указать вознаграждение и связанную привычку."
            )

        # 2. Время выполнения не больше 120 секунд
        duration = data.get("duration")
        if duration and duration > 120:
            raise serializers.ValidationError(
                "Время выполнения привычки не должно превышать 120 секунд."
            )

        # 3. В related_habit только приятные привычки
        related_habit = data.get("related_habit")
        if related_habit and not related_habit.is_pleasant:
            raise serializers.ValidationError(
                "В связанные привычки можно добавлять только приятные привычки."
            )

        # 4. У приятной привычки не может быть reward или related_habit
        is_pleasant = data.get("is_pleasant")
        if is_pleasant and (data.get("reward") or related_habit):
            raise serializers.ValidationError(
                "У приятной привычки не может быть вознаграждения или связанной привычки."
            )

        return data
