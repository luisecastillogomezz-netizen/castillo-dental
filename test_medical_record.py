import os
from models import Patient, MedicalRecord
from storage import save_patients, load_patients, DB_FILE

def test_medical_features():
    print("Running medical record verification...")
    
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)

    # 1. Create Patient with Medical Record
    p = Patient("999999", "Medical Test", "555-9999", "01/01/2000")
    
    # 2. Update Medical Fields
    p.medical_record.reason_consultation = "Dolor Muela"
    p.medical_record.allergies = "Penicilina"
    p.medical_record.odontogram["18"] = "Caries"
    p.medical_record.odontogram["21"] = "Ausente"
    
    # 3. Save
    patients = {p.id_number: p}
    save_patients(patients)
    print("✓ Saved patient with medical record")

    # 4. Load and Verify
    loaded_patients = load_patients()
    loaded_p = loaded_patients["999999"]
    
    assert loaded_p.medical_record.reason_consultation == "Dolor Muela"
    assert loaded_p.medical_record.allergies == "Penicilina"
    assert loaded_p.medical_record.odontogram["18"] == "Caries"
    assert loaded_p.medical_record.odontogram["21"] == "Ausente"
    print("✓ Loaded and verified medical record fields")
    
    # Clean up
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
        
    print("\nALL MEDICAL TESTS PASSED!")

if __name__ == "__main__":
    test_medical_features()
