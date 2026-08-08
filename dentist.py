class Dentist:

    def __init__(self, dentist_id, name):

        self.dentist_id = dentist_id
        self.name = name
        self.available_time = 9

    def __str__(self):
        return f"Dentist ID: {self.dentist_id}, Name: {self.name}, Available At: {self.available_time}:00"