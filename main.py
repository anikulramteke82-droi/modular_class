from department import Department
from doctor import Doctor
from patient import Patient
from appointment import Appointment
from prescription import Prescription
from billing import Billing
from hospital import Hospital

# Example Usage
def main():
    # Create hospital
    hospital = Hospital("City Hospital", "123 Main St")

    # Create departments
    cardiology = Department("Cardiology")
    neurology = Department("Neurology")
    hospital.add_department(cardiology)
    hospital.add_department(neurology)

    # Create doctors
    dr_smith = Doctor("Dr. Smith", "Cardiologist", cardiology)
    dr_jones = Doctor("Dr. Jones", "Neurologist", neurology)

    # Admit patient
    patient1 = Patient("John Doe", 45)
    hospital.admit_patient(patient1)

    # Schedule appointment
    appointment1 = Appointment(patient1, dr_smith, "2026-02-06")

    # Diagnosis and prescription
    prescription1 = Prescription(patient1, dr_smith, "Hypertension", ["MedicineA", "MedicineB"])
    print("\n--- Prescription Generated ---")
    details = prescription1.get_prescription_details()
    print(f"Patient: {details['Patient Name']}, Age: {details['Patient Age']}, Doctor: {details['Doctor Name']}, Specialization: {details['Doctor Specialization']}, Department: {details['Department']}, Diagnosis: {details['Diagnosis']}, Medicines: {details['Medicines']}")

    # Billing
    billing1 = Billing(patient1, ["Consultation", "Medicine"], 500.0)
    billing1.make_payment()
    hospital.discharge_patient(patient1)

    # Re-checkup scheduling
    appointment2 = Appointment(patient1, dr_smith, "2026-03-01")

    # Print all information
    print("\n--- Hospital Information ---")
    print(f"Hospital: {hospital.name}, Address: {hospital.address}")
    print("Departments:")
    for dept in hospital.departments:
        print(f"  - {dept.name} (Doctors: {[doc.name for doc in dept.doctors]})")

    print("\nDoctors:")
    for dept in hospital.departments:
        for doc in dept.doctors:
            print(f"  - {doc.name}, Specialization: {doc.specialization}, Department: {doc.department.name}")

    print("\nPatients:")
    for pat in hospital.patients:
        print(f"  - {pat.name}, Age: {pat.age}, Admitted: {pat.admitted}")
        print(f"    Medical History: {pat.medical_history}")
        print(f"    Prescriptions:")
        for pres in pat.prescriptions:
            if hasattr(pres, 'get_prescription_details'):
                details = pres.get_prescription_details()
                print(f"      Patient: {details['Patient Name']}, Age: {details['Patient Age']}, Doctor: {details['Doctor Name']}, Specialization: {details['Doctor Specialization']}, Department: {details['Department']}, Diagnosis: {details['Diagnosis']}, Medicines: {details['Medicines']}")
            else:
                print(f"      Diagnosis: {pres.diagnosis}, Medicines: {pres.medicines}, Doctor: {pres.doctor.name}")

    print("\nAppointments:")
    for dept in hospital.departments:
        for doc in dept.doctors:
            for appt in doc.appointments:
                print(f"  - Patient: {appt.patient.name}, Doctor: {appt.doctor.name}, Date: {appt.date}")

    print("\nBilling:")
    print(f"  Patient: {billing1.patient.name}, Services: {billing1.services}, Amount: {billing1.amount}, Paid: {billing1.paid}")

    print("\nRe-checkup scheduled for {0} with {1} on {2}".format(patient1.name, dr_smith.name, appointment2.date))

if __name__ == "__main__":
    main()
