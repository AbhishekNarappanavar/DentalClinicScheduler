# Dental Clinic Scheduler

## Overview

This project automates appointment scheduling in a dental clinic by assigning patients to available dentists and operatories while preventing double-booking.

## Features

* Patient management
* Dentist management
* Operatory management
* Automatic appointment scheduling
* Prevention of operatory conflicts
* Prevention of dentist conflicts
* Efficiency analysis based on the number of operatories

## Assumptions

* Clinic starts operations at 9:00 AM.
* Operation duration ranges from 1 to 8 hours.
* Scheduling follows a First Come First Serve (FCFS) approach.
* A dentist can handle only one patient at a time.
* An operatory can be assigned to only one patient at a time.

## Scheduling Strategy

For each patient:

1. Find the dentist available earliest.
2. Find the operatory available earliest.
3. Schedule the patient at the earliest possible time.
4. Update resource availability.
5. Generate an appointment record.

## Efficiency Analysis

The system evaluates clinic performance by simulating schedules with different numbers of operatories and comparing total completion times.

## How to Run

```bash
python main.py
```

## Author

Abhishek Narappanavar
