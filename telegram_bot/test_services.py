from unittest.mock import Mock, patch

from django.test import TestCase

from telegram_bot.services import send_telegram_message


class TelegramServiceTest(TestCase):
    """Тесты для отправки сообщений в Telegram."""

    @patch("telegram_bot.services.requests.post")
    def test_send_message_success(self, mock_post):
        """Успешная отправка (с моком и токеном)."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_post.return_value = mock_response

        with self.settings(TELEGRAM_BOT_TOKEN="test-token"):
            result = send_telegram_message("123456", "Тест")
            self.assertTrue(result)
        mock_post.assert_called_once()

    @patch("telegram_bot.services.requests.post")
    def test_send_message_failure(self, mock_post):
        """Ошибка при отправке."""
        mock_response = Mock()
        mock_response.status_code = 400
        mock_post.return_value = mock_response

        result = send_telegram_message("123456", "Тест")
        self.assertFalse(result)

    def test_send_message_no_token(self):
        """Без токена — False."""
        with self.settings(TELEGRAM_BOT_TOKEN=None):
            result = send_telegram_message("123456", "Тест")
            self.assertFalse(result)
