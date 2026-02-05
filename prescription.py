from typing import List
from doctor import Doctor
from patient import Patient
from department import Department

class Prescription(Doctor, Patient, Department):
    def __init__(self, patient: Patient, doctor: Doctor, diagnosis: str, medicines: List[str]):
        Department.__init__(self, doctor.department.name)
        Doctor.__init__(self, doctor.name, doctor.specialization, doctor.department)
        Patient.__init__(self, patient.name, patient.age)
        self.diagnosis = diagnosis
        self.medicines = medicines
        self._original_patient = patient
        self._original_doctor = doctor
        patient.prescriptions.append(self)
        patient.medical_history.append(diagnosis)

    def get_prescription_details(self):
        return {
            'Patient Name': self.name,
            'Patient Age': self.age,
            'Doctor Name': self._original_doctor.name,
            'Doctor Specialization': self._original_doctor.specialization,
            'Department': self._original_doctor.department.name,
            'Diagnosis': self.diagnosis,
            'Medicines': self.medicines
        }
