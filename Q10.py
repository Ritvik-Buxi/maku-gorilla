class Time:
    def __init__(self, hours, minutes):
        if not (0 <= hours <= 23):
            raise ValueError("Hours must be between 0 and 23.")
        if not (0 <= minutes <= 59):
            raise ValueError("Minutes must be between 0 and 59.")
        self.hours = hours
        self.minutes = minutes

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}"
    
