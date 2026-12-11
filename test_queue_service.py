import unittest

from queue_service import QueueService


class QueueServiceTests(unittest.TestCase):
    def setUp(self):
        self.queue = QueueService()

    def test_calls_tickets_in_issue_order(self):
        first = self.queue.issue_ticket()
        second = self.queue.issue_ticket()

        self.assertEqual(self.queue.call_next(3), "Талон 1, окно 3")
        self.assertEqual(first.status, "Вызван")
        self.assertEqual(self.queue.call_next(3), "Окно 3 занято")
        self.assertEqual(second.status, "Ожидает")
        self.assertEqual(self.queue.call_next(1), "Талон 2, окно 1")
        self.assertEqual(second.status, "Вызван")

    def test_empty_queue_leaves_window_free(self):
        self.assertEqual(self.queue.call_next(1), "Ожидающих нет")
        self.queue.issue_ticket()
        self.assertEqual(self.queue.call_next(1), "Талон 1, окно 1")

    def test_finishing_service_releases_window(self):
        first = self.queue.issue_ticket()
        self.queue.issue_ticket()
        self.queue.call_next(1)

        self.assertEqual(self.queue.finish_service(1), "Талон 1 обслужен")
        self.assertEqual(first.status, "Обслужен")
        self.assertEqual(self.queue.finish_service(1), "Окно 1 свободно")
        self.assertEqual(self.queue.call_next(1), "Талон 2, окно 1")
