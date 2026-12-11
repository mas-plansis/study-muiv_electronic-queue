from collections import deque
from dataclasses import dataclass


@dataclass
class Ticket:
    number: int
    status: str = "Ожидает"


class QueueService:
    def __init__(self):
        self.waiting = deque()
        self.next_number = 1
        self.active_by_window = {}

    def issue_ticket(self):
        ticket = Ticket(number=self.next_number)
        self.next_number += 1
        self.waiting.append(ticket)
        return ticket

    def call_next(self, window: int) -> str:
        if window in self.active_by_window:
            return f"Окно {window} занято"
        if not self.waiting:
            return "Ожидающих нет"

        ticket = self.waiting.popleft()
        ticket.status = "Вызван"
        self.active_by_window[window] = ticket
        return f"Талон {ticket.number}, окно {window}"

    def finish_service(self, window: int) -> str:
        ticket = self.active_by_window.pop(window, None)
        if ticket is None:
            return f"Окно {window} свободно"

        ticket.status = "Обслужен"
        return f"Талон {ticket.number} обслужен"
