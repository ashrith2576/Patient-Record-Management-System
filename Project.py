import json
import os
from datetime import datetime

class Patient:
    def __init__(self, patient_id, name, age, gender, diagnosis, prescription):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.diagnosis = diagnosis
        self.prescription = prescription
        self.date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "Patient ID": self.patient_id,
            "Name": self.name,
            "Age": self.age,
            "Gender": self.gender,
            "Diagnosis": self.diagnosis,
            "Prescription": self.prescription,
            "Last Updated": self.date
        }


class PatientRecordSystem:
    def __init__(self, filename="patients.json"):
        self.filename = filename
        self.records = self.load_records()

    def load_records(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                return json.load(file)
        return {}

    def save_records(self):
        with open(self.filename, "w") as file:
            json.dump(self.records, file, indent=4)

    def add_patient(self, patient):
        self.records[patient.patient_id] = patient.to_dict()
        self.save_records()

    def get_patient(self, patient_id):
        return self.records.get(patient_id, "Patient not found")

    def update_patient(self, patient_id, diagnosis=None, prescription=None):
        if patient_id in self.records:
            if diagnosis:
                self.records[patient_id]["Diagnosis"] = diagnosis
            if prescription:
                self.records[patient_id]["Prescription"] = prescription
            self.records[patient_id]["Last Updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.save_records()
            return "Patient record updated"
        return "Patient not found"

    def delete_patient(self, patient_id):
        if patient_id in self.records:
            del self.records[patient_id]
            self.save_records()
            return "Patient record deleted"
        return "Patient not found"


system = PatientRecordSystem()

patient1 = Patient(
    patient_id="P001",
    name="Ravi Kumar",
    age=35,
    gender="Male",
    diagnosis="Diabetes",
    prescription="Metformin"
)

system.add_patient(patient1)

record = system.get_patient("P001")

if isinstance(record, dict):
    print("Patient Details:")
    print("----------------")
    for key, value in record.items():
        print(f"{key}: {value}")
else:
    print(record)
