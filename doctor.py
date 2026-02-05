from typing import List
from department import Department

class Doctor:
    def __init__(self, name: str, specialization: str, department: Department):
        self.name = name
        self.specialization = specialization
        self.department = department
        self.appointments: List['Appointment'] = []
        department.add_doctor(self)
