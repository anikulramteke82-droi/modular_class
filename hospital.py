from typing import List
from department import Department
from patient import Patient

class Hospital:
    def __init__(self, name: str, address: str):
        self.name = name
        self.address = address
        self.departments: List[Department] = []
        self.patients: List[Patient] = []

    def add_department(self, department: Department):
        self.departments.append(department)

    def admit_patient(self, patient: Patient):
        patient.admitted = True
        self.patients.append(patient)
        print(f"Patient {patient.name} admitted.")

    def discharge_patient(self, patient: Patient):
        patient.admitted = False
        print(f"Patient {patient.name} discharged.")
