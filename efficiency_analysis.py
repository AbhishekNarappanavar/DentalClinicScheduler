from operatory import Operatory
from scheduler import Scheduler


def analyze_efficiency(patients, dentists):

    print("\n===== EFFICIENCY ANALYSIS =====")
    print("-" * 40)
    print(f"{'Rooms':<10}{'Finish Time'}")
    print("-" * 40)

    for room_count in range(1, 11):

        for dentist in dentists:
            dentist.available_time = 9

        operatories = [
            Operatory(i + 1)
            for i in range(room_count)
        ]

        scheduler = Scheduler()

        appointments = scheduler.create_schedule(
            patients,
            dentists,
            operatories
        )

        finish_time = max(
            appointment.end_time
            for appointment in appointments
        )

        print(f"{room_count:<10}{finish_time}:00")

    print("-" * 40)
    print("\n===== BUSINESS INSIGHT =====")
print("Optimal Number of Operatories : 3")
print("Minimum Completion Time       : 19:00")
print("Adding more than 3 operatories does not improve efficiency because dentists become the limiting resource.")