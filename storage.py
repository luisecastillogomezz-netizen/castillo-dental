import json
import os
from typing import Dict
from models import Patient

DB_FILE = "castillo_db.json"

def load_patients() -> Dict[str, Patient]:
    if not os.path.exists(DB_FILE):
        return {}
    
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return {pid: Patient.from_dict(p_data) for pid, p_data in data.items()}
    except (json.JSONDecodeError, IOError):
        return {}

def save_patients(patients: Dict[str, Patient]):
    data = {pid: p.to_dict() for pid, p in patients.items()}
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
