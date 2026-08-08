class Appointment:

    def __init__(self, patient, dentist, operatory, start_time, end_time):

        self.patient = patient
        self.dentist = dentist
        self.operatory = operatory
        self.start_time = start_time
        self.end_time = end_time

    def __str__(self):
        return (
            f"{self.patient.name:<10} | "
            f"{self.patient.treatment:<20} | "
            f"{self.dentist.name:<12} | "
            f"Room {self.operatory.operatory_id:<2} | "
            f"{self.start_time}:00 - {self.end_time}:00"
        )