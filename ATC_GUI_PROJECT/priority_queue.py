import heapq

PRIORITY_MAP = {
    1: "Emergency",
    2: "Medical",
    3: "VIP",
    4: "Regular"
}

OPERATION_MAP = {
    1: "Landing",
    2: "Take-off"
}

class AircraftQueue:
    def __init__(self):
        self.queue = []

    def add_aircraft(self, aircraft):
        heapq.heappush(self.queue, aircraft)

    def get_display_data(self):
        return sorted(self.queue)
