from appointment import Appointment


class Scheduler:

    def __init__(self):
        self.appointments = []

    def create_schedule(self, patients, dentists, operatories):

        for patient in patients:

            dentist = min(
                dentists,
                key=lambda d: d.available_time
            )

            operatory = min(
                operatories,
                key=lambda o: o.available_time
            )

            start_time = max(
                dentist.available_time,
                operatory.available_time
            )

            end_time = start_time + patient.duration

            appointment = Appointment(
                patient,
                dentist,
                operatory,
                start_time,
                end_time
            )

            self.appointments.append(appointment)

            dentist.available_time = end_time
            operatory.available_time = end_time

        return self.appointments
    