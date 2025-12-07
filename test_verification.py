import os
from models import Patient, ClinicalHistory
from storage import save_patients, load_patients, DB_FILE

def test_verification():
    print("Running verification tests...")
    
    # Clean up previous test db
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)

    # 1. Create Patient
    p = Patient("123456", "Test Patient", "555-0101", "01/01/1990")
    assert p.name == "Test Patient"
    assert p.history == []
    print("✓ Patient creation passed")

    # 2. Add History
    h = ClinicalHistory("Dolor", "Limpieza", "Paciente nervioso")
    p.add_history(h)
    assert len(p.history) == 1
    assert p.history[0].description == "Dolor"
    print("✓ Clinical History addition passed")

    # 3. Save to JSON
    patients = {p.id_number: p}
    save_patients(patients)
    assert os.path.exists(DB_FILE)
    print("✓ Save to JSON passed")

    # 4. Load from JSON
    loaded_patients = load_patients()
    assert "123456" in loaded_patients
    loaded_p = loaded_patients["123456"]
    assert loaded_p.name == "Test Patient"
    assert len(loaded_p.history) == 1
    assert loaded_p.history[0].treatment == "Limpieza"
    print("✓ Load from JSON passed")

    # Clean up
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
    
    print("\nALL TESTS PASSED!")

if __name__ == "__main__":
    test_verification()
