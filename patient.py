from typing import List, TYPE_CHECKING
if TYPE_CHECKING:
    from .prescription import Prescription

class Patient:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
        self.admitted = False
        self.medical_history: List[str] = []
        self.prescriptions: List['Prescription'] = []
