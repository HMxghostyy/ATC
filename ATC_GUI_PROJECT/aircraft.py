class Aircraft:
    def __init__(self, flight_number, operation_type, priority):
        self.flight_number = flight_number
        self.operation_type = operation_type
        self.priority = priority 

    def __lt__(self, other):
        return self.priority < other.priority
