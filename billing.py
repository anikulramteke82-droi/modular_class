from typing import List
from patient import Patient

class Billing:
    def __init__(self, patient: Patient, services: List[str], amount: float):
        self.patient = patient
        self.services = services
        self.amount = amount
        self.paid = False

    def make_payment(self):
        self.paid = True
