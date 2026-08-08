class Operatory:

    def __init__(self, operatory_id):

        self.operatory_id = operatory_id
        self.available_time = 9

    def __str__(self):
        return f"Operatory {self.operatory_id}, Available At: {self.available_time}:00"
    