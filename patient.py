class Patient:

    def __init__(self, patient_id, name, treatment, duration):
        self.patient_id = patient_id
        self.name = name
        self.treatment = treatment
        self.duration = duration

    def __str__(self):
        return f"Patient ID: {self.patient_id}, Name: {self.name}, Treatment: {self.treatment}, Duration: {self.duration} hour(s)"