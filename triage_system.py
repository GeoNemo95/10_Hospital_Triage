import itertools
import heapq

class TriageSystem:

    def __init__(self) -> None:
        self.__heap: list[tuple[int, int, str]] = []
        self.__arrival_count = itertools.count(1)

    def add_patient(self, name: str, severity: int) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Patient name must be a full string")

        if not isinstance(severity, int) or not (1 <= severity <= 5):
            raise ValueError("Severity must be a number from 1 to 5")

        arrival_order = next(self.__arrival_count)
        heapq.heappush(self.__heap, (-severity, arrival_order, name.strip()))

    def process_next(self) -> tuple[str, int] | None:
        if not self.__heap:
            return None
        neg_severity, arrival_order, name = heapq.heappop(self.__heap)
        return (name, -neg_severity)

    def peek_next(self) -> tuple[str, int] | None:
        if not self.__heap:
            return None
        neg_severity, arrival_order, name = self.__heap[0]
        return (name, -neg_severity)

    def is_empty(self) -> bool:
        return len(self.__heap) == 0

    def size(self):
        return len(self.__heap)

    def clear(self):
        self.__heap.clear()
        self.__arrival_count = itertools.count(1)