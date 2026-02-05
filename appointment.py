from patient import Patient
from doctor import Doctor

class Appointment:
    def __init__(self, patient: Patient, doctor: Doctor, date: str):
        self.patient = patient
        self.doctor = doctor
        self.date = date
        doctor.appointments.append(self)
