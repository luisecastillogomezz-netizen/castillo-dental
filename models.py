import datetime
from typing import List, Dict, Optional

class ClinicalHistory:
    def __init__(self, description: str, treatment: str, notes: str = ""):
        self.date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.description = description
        self.treatment = treatment
        self.notes = notes

    def to_dict(self) -> Dict:
        return {
            "date": self.date,
            "description": self.description,
            "treatment": self.treatment,
            "notes": self.notes
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'ClinicalHistory':
        history = cls(data["description"], data["treatment"], data.get("notes", ""))
        history.date = data["date"]
        return history

class MedicalRecord:
    def __init__(self):
        self.address = ""
        self.sex = ""
        self.reason_consultation = ""
        self.current_illness = ""
        self.anticoagulants = "No"
        self.coagulation_problems = "No"
        self.allergies = "No"
        self.habits = "Ninguno"
        self.medical_background = "No refiere"
        self.diagnosis = ""
        self.treatment_plan = ""
        self.budget = ""
        self.rx_type = ""
        self.odontogram: Dict[str, str] = {}  # Tooth ID -> Status (e.g., "18": "Sano")

    def to_dict(self) -> Dict:
        return {
            "address": self.address,
            "sex": self.sex,
            "reason_consultation": self.reason_consultation,
            "current_illness": self.current_illness,
            "anticoagulants": self.anticoagulants,
            "coagulation_problems": self.coagulation_problems,
            "allergies": self.allergies,
            "habits": self.habits,
            "medical_background": self.medical_background,
            "diagnosis": self.diagnosis,
            "treatment_plan": self.treatment_plan,
            "budget": self.budget,
            "rx_type": self.rx_type,
            "odontogram": self.odontogram
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'MedicalRecord':
        record = cls()
        record.address = data.get("address", "")
        record.sex = data.get("sex", "")
        record.reason_consultation = data.get("reason_consultation", "")
        record.current_illness = data.get("current_illness", "")
        record.anticoagulants = data.get("anticoagulants", "No")
        record.coagulation_problems = data.get("coagulation_problems", "No")
        record.allergies = data.get("allergies", "No")
        record.habits = data.get("habits", "Ninguno")
        record.medical_background = data.get("medical_background", "No refiere")
        record.diagnosis = data.get("diagnosis", "")
        record.treatment_plan = data.get("treatment_plan", "")
        record.budget = data.get("budget", "")
        record.rx_type = data.get("rx_type", "")
        record.odontogram = data.get("odontogram", {})
        return record

class Patient:
    def __init__(self, id_number: str, name: str, phone: str, birthdate: str):
        self.id_number = id_number
        self.name = name
        self.phone = phone
        self.birthdate = birthdate
        self.history: List[ClinicalHistory] = []
        self.medical_record = MedicalRecord()

    def add_history(self, history: ClinicalHistory):
        self.history.append(history)

    def to_dict(self) -> Dict:
        return {
            "id_number": self.id_number,
            "name": self.name,
            "phone": self.phone,
            "birthdate": self.birthdate,
            "history": [h.to_dict() for h in self.history],
            "medical_record": self.medical_record.to_dict()
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'Patient':
        patient = cls(data["id_number"], data["name"], data["phone"], data["birthdate"])
        if "history" in data:
            patient.history = [ClinicalHistory.from_dict(h) for h in data["history"]]
        if "medical_record" in data:
            patient.medical_record = MedicalRecord.from_dict(data["medical_record"])
        return patient
