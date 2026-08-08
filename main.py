from patient import Patient
from dentist import Dentist
from operatory import Operatory
from appointment import Appointment
from scheduler import Scheduler
from efficiency_analysis import analyze_efficiency

# Create Patients
''' patients = [
    Patient(1, "Abhi", "Root Canal", 2),
    Patient(2, "Rakesh", "Dental Implant", 1),
    Patient(3, "Sangu", "Teeth Cleaning", 4),
    Patient(4, "Karan", "Braces Consultation", 3),
    Patient(5, "Basu", "Teeth Whitening", 2),
    Patient(6, "Raju", "Dental Filling", 5),
    Patient(7, "Anand", "Crown Fitting", 6)

] '''

patients = []

num_patients = int(input("Enter number of patients: "))

for i in range(num_patients):

    print(f"\nEnter details for Patient {i+1}")

    name = input("Patient Name: ")

    treatment = input("Treatment Name: ")

    while True:

        duration = int(input("Duration (1-8 hours): "))

        if 1 <= duration <= 8:
            break

        print("Invalid duration. Please enter between 1 and 8 hours.")

    patients.append(
        Patient(
            i + 1,
            name,
            treatment,
            duration
        )
    )

# Create Dentists
dentists = [
    Dentist(1, "Dr. Smith"),
    Dentist(2, "Dr. Brown"),
    Dentist(3, "Dr. Wilson")
]

print("\n===== PATIENTS =====")
for patient in patients:
    print(patient)

print("\n===== DENTISTS =====")
for dentist in dentists:
    print(dentist)

# Simulate appointments
dentists[0].available_time = 11
dentists[1].available_time = 10

print("\n===== UPDATED DENTIST AVAILABILITY =====")
for dentist in dentists:
    print(dentist)

#Create Operatory
operatories = [
    Operatory(1),
    Operatory(2),
    Operatory(3)
]

print("\n===== OPERATORIES =====")

for operatory in operatories:
    print(operatory)

operatories[0].available_time = 12

print("\n===== UPDATED OPERATORY STATUS =====")

for operatory in operatories:
    print(operatory)

#Create Appointment
appointment1 = Appointment(
    patients[0],
    dentists[0],
    operatories[0],
    9,
    11
)

print("\n===== SAMPLE APPOINTMENT =====")
print(appointment1)

#Create Scheduler
scheduler = Scheduler()

appointments = scheduler.create_schedule(
    patients,
    dentists,
    operatories
)

print("\n===== FINAL SCHEDULE =====")
print("-" * 80)
print(
    f"{'Patient':<10} | "
    f"{'Treatment':<20} | "
    f"{'Dentist':<12} | "
    f"{'Room':<6} | "
    f"{'Time'}"
)
print("-" * 80)

'''for appointment in appointments:
    print(appointment)
'''

with open("schedule.txt", "w") as file:

    file.write("===== FINAL SCHEDULE =====\n\n")

    for appointment in appointments:
        file.write(str(appointment) + "\n")
print("-" * 80)

# Efficiency Analysis

for dentist in dentists:
    dentist.available_time = 9

analyze_efficiency(
    patients,
    dentists
)

print("\n===== SUMMARY =====")

print(f"Total Patients      : {len(patients)}")
print(f"Total Dentists      : {len(dentists)}")
print(f"Total Operatories   : {len(operatories)}")
print(f"Total Appointments  : {len(appointments)}")

clinic_finish_time = max(
    appointment.end_time
    for appointment in appointments
)

print(f"Clinic Finish Time  : {clinic_finish_time}:00")