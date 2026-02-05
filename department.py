from typing import List

class Department:
    def __init__(self, name: str):
        self.name = name
        self.doctors: List['Doctor'] = []

    def add_doctor(self, doctor: 'Doctor'):
        self.doctors.append(doctor)
