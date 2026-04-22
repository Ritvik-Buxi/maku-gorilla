class Time():
    def __init__(self, hours, minutes, seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds

    def display_time(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

    def add_time(self, other_time):
        total_seconds = self.seconds + other_time.seconds
        total_minutes = self.minutes + other_time.minutes + total_seconds // 60
        total_hours = self.hours + other_time.hours + total_minutes // 60

        # Update the time with the new values
        self.seconds = total_seconds % 60
        self.minutes = total_minutes % 60
        self.hours = total_hours % 24  # Assuming we want to wrap around after 24 hours