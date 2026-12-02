from celery import shared_task

from habits.models import Habit

from .services import send_telegram_message


@shared_task
def send_habit_reminder(habit_id):
    """Отправляет напоминание о конкретной привычке."""
    try:
        habit = Habit.objects.get(id=habit_id)
    except Habit.DoesNotExist:
        return "Привычка не найдена"

    # Получаем chat_id из профиля пользователя
    chat_id = getattr(habit.user.profile, "telegram_chat_id", None)
    if not chat_id:
        return "У пользователя нет chat_id"

    text = (
        f"⏰ <b>Напоминание о привычке</b>\n\n"
        f"<b>Действие:</b> {habit.action}\n"
        f"<b>Место:</b> {habit.place}\n"
        f"<b>Время:</b> {habit.time}\n"
    )

    success = send_telegram_message(chat_id, text)
    return f"Отправлено: {success}"


# @shared_task
# def send_all_habit_reminders():
#     """Проверяет привычки и отправляет напоминания на текущий час."""
#     now = timezone.now()
#
#     habits = Habit.objects.filter(
#         time__hour=now.hour,
#         time__minute=now.minute,
#     )
#
#     count = 0
#     for habit in habits:
#         send_habit_reminder.delay(habit.id)
#         count += 1
#
#     return f"Отправлено напоминаний: {count}"
@shared_task
def send_all_habit_reminders():
    habits = Habit.objects.all()  # для теста — все привычки
    count = 0
    for habit in habits:
        send_habit_reminder.delay(habit.id)
        count += 1
    return f"Отправлено напоминаний: {count}"
