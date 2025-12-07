import sys
from typing import Dict, List
from models import Patient, ClinicalHistory
from storage import load_patients, save_patients
from utils import clear_screen, print_header, get_input

patients: Dict[str, Patient] = {}

def register_patient():
    print_header("REGISTRO DE PACIENTE")
    id_number = get_input("Cédula / DNI: ")
    if id_number in patients:
        print("\nError: Ya existe un paciente con esa cédula.")
        input("\nPresione Enter para continuar...")
        return

    name = get_input("Nombre Completo: ")
    phone = get_input("Teléfono: ")
    birthdate = get_input("Fecha de Nacimiento (DD/MM/AAAA): ")

    new_patient = Patient(id_number, name, phone, birthdate)
    patients[id_number] = new_patient
    save_patients(patients)
    print("\n¡Paciente registrado exitosamente!")
    input("\nPresione Enter para continuar...")

def search_patient():
    print_header("BUSCAR PACIENTE")
    search_term = get_input("Ingrese Cédula o Nombre: ").lower()
    
    found = []
    for p in patients.values():
        if search_term in p.id_number.lower() or search_term in p.name.lower():
            found.append(p)
    
    if not found:
        print("\nNo se encontraron pacientes.")
        input("\nPresione Enter para continuar...")
        return

    print(f"\nSe encontraron {len(found)} pacientes:")
    for i, p in enumerate(found):
        print(f"{i+1}. {p.name} (C.I: {p.id_number})")
    
    print("\n0. Volver al menú principal")
    try:
        selection = int(input("\nSeleccione un paciente para ver detalles (0 para salir): "))
        if selection > 0 and selection <= len(found):
            manage_patient(found[selection-1])
    except ValueError:
        pass

def manage_patient(patient: Patient):
    while True:
        print_header(f"PACIENTE: {patient.name.upper()}")
        print(f"Cédula: {patient.id_number}")
        print(f"Teléfono: {patient.phone}")
        print(f"Fecha Nac.: {patient.birthdate}")
        print("-" * 50)
        print("1. Ver Historia Clínica (Evoluciones)")
        print("2. Agregar Evolución/Tratamiento")
        print("3. Ficha Médica (Anamnesis y Odontodiagrama)")
        print("4. Ver Ficha Completa")
        print("5. Volver")
        
        option = input("\nSeleccione una opción: ").strip()
        
        if option == '1':
            view_clinical_history(patient)
        elif option == '2':
            add_clinical_history(patient)
        elif option == '3':
            manage_medical_record(patient)
        elif option == '4':
            print_full_record(patient)
        elif option == '5':
            break

def manage_medical_record(patient: Patient):
    while True:
        print_header(f"FICHA MÉDICA - {patient.name}")
        mr = patient.medical_record
        print(f"1. Datos Personales y Anamnesis")
        print(f"2. Odontodiagrama")
        print(f"3. Volver")
        
        option = input("\nSeleccione una opción: ").strip()
        
        if option == '1':
            edit_anamnesis(patient)
        elif option == '2':
            manage_odontogram(patient)
        elif option == '3':
            break

def edit_anamnesis(patient: Patient):
    mr = patient.medical_record
    print_header(f"EDITAR ANAMNESIS - {patient.name}")
    
    print("Presione Enter para mantener el valor actual entre corchetes []\n")
    
    mr.address = input(f"Dirección [{mr.address}]: ").strip() or mr.address
    mr.sex = input(f"Sexo [{mr.sex}]: ").strip() or mr.sex
    mr.reason_consultation = input(f"Motivo Consulta [{mr.reason_consultation}]: ").strip() or mr.reason_consultation
    mr.current_illness = input(f"Enfermedad Actual [{mr.current_illness}]: ").strip() or mr.current_illness
    
    mr.anticoagulants = input(f"¿Toma Anticoagulantes? [{mr.anticoagulants}]: ").strip() or mr.anticoagulants
    mr.coagulation_problems = input(f"¿Problemas de Coagulación? [{mr.coagulation_problems}]: ").strip() or mr.coagulation_problems
    mr.allergies = input(f"¿Alergias? [{mr.allergies}]: ").strip() or mr.allergies
    mr.habits = input(f"Hábitos [{mr.habits}]: ").strip() or mr.habits
    mr.medical_background = input(f"Antecedentes Médicos [{mr.medical_background}]: ").strip() or mr.medical_background
    
    mr.diagnosis = input(f"Diagnóstico [{mr.diagnosis}]: ").strip() or mr.diagnosis
    mr.treatment_plan = input(f"Plan de Tratamiento [{mr.treatment_plan}]: ").strip() or mr.treatment_plan
    mr.budget = input(f"Presupuesto [{mr.budget}]: ").strip() or mr.budget
    mr.rx_type = input(f"Tipo de RX [{mr.rx_type}]: ").strip() or mr.rx_type
    
    save_patients(patients)
    print("\n¡Ficha médica actualizada!")
    input("\nPresione Enter para ver la ficha completa...")
    print_full_record(patient)

def print_full_record(patient: Patient):
    print_header(f"FICHA COMPLETA - {patient.name}")
    mr = patient.medical_record
    
    print("--- DATOS PERSONALES ---")
    print(f"Cédula: {patient.id_number}")
    print(f"Nombre: {patient.name}")
    print(f"Teléfono: {patient.phone}")
    print(f"Fecha Nac.: {patient.birthdate}")
    
    print("\n--- ANAMNESIS ---")
    print(f"Dirección: {mr.address}")
    print(f"Sexo: {mr.sex}")
    print(f"Motivo Consulta: {mr.reason_consultation}")
    print(f"Enfermedad Actual: {mr.current_illness}")
    print(f"Anticoagulantes: {mr.anticoagulants}")
    print(f"Problemas Coagulación: {mr.coagulation_problems}")
    print(f"Alergias: {mr.allergies}")
    print(f"Hábitos: {mr.habits}")
    print(f"Antecedentes Médicos: {mr.medical_background}")
    print(f"Diagnóstico: {mr.diagnosis}")
    print(f"Plan Tratamiento: {mr.treatment_plan}")
    print(f"Presupuesto: {mr.budget}")
    print(f"Tipo RX: {mr.rx_type}")
    
    print("\n--- ODONTODIAGRAMA ---")
    # Standard teeth ISO 3950
    teeth_quadrants = [
        range(18, 10, -1), range(21, 29), # Upper
        range(48, 40, -1), range(31, 39)  # Lower
    ]
    
    all_teeth = []
    for quadrant in teeth_quadrants:
        all_teeth.extend(quadrant)
    
    # Sort for display if preferred, or keep quadrant order. 
    # Let's sort numerically for the list view to be clean.
    all_teeth.sort()
    
    for tooth_num in all_teeth:
        tooth_str = str(tooth_num)
        status = mr.odontogram.get(tooth_str, "Sano")
        print(f"  Diente {tooth_str}: {status}")
            
    print("\n--- HISTORIA CLÍNICA ---")
    if not patient.history:
        print("Sin registros.")
    else:
        for entry in patient.history:
            print(f"[{entry.date}] {entry.description} - {entry.treatment}")
            if entry.notes:
                print(f"  Notas: {entry.notes}")

    input("\nPresione Enter para continuar...")

def manage_odontogram(patient: Patient):
    while True:
        print_header(f"ODONTODIAGRAMA - {patient.name}")
        mr = patient.medical_record
        
        # Display current status of modified teeth
        if not mr.odontogram:
            print("Todos los dientes están marcados como 'Sano' (por defecto).")
        else:
            print("Estado de los dientes:")
            for tooth, status in sorted(mr.odontogram.items()):
                print(f"  Diente {tooth}: {status}")
        
        print("\nOpciones:")
        print("1. Modificar estado de un diente")
        print("2. Volver")
        
        option = input("\nSeleccione una opción: ").strip()
        
        if option == '1':
            tooth = input("Número de Diente (ej. 18, 21): ").strip()
            if not tooth: continue
            
            status = input(f"Estado para el diente {tooth} (ej. Caries, Ausente, Sano): ").strip()
            if status:
                if status.lower() == "sano":
                    if tooth in mr.odontogram:
                        del mr.odontogram[tooth] # Remove from dict if healthy to save space
                else:
                    mr.odontogram[tooth] = status
                save_patients(patients)
                print(f"\nDiente {tooth} actualizado.")
        elif option == '2':
            break

def view_clinical_history(patient: Patient):
    print_header(f"HISTORIA CLÍNICA - {patient.name}")
    if not patient.history:
        print("No hay registros en la historia clínica.")
    else:
        for entry in patient.history:
            print(f"[{entry.date}]")
            print(f"Motivo/Descripción: {entry.description}")
            print(f"Tratamiento: {entry.treatment}")
            if entry.notes:
                print(f"Notas: {entry.notes}")
            print("-" * 30)
    input("\nPresione Enter para continuar...")

def add_clinical_history(patient: Patient):
    print_header(f"NUEVA EVOLUCIÓN - {patient.name}")
    description = get_input("Motivo/Descripción: ")
    treatment = get_input("Tratamiento realizado: ")
    notes = input("Notas adicionales (opcional): ").strip()
    
    new_entry = ClinicalHistory(description, treatment, notes)
    patient.add_history(new_entry)
    save_patients(patients)
    print("\n¡Historia actualizada exitosamente!")
    input("\nPresione Enter para continuar...")

def list_patients():
    print_header("LISTA DE PACIENTES")
    if not patients:
        print("No hay pacientes registrados.")
    else:
        for p in patients.values():
            print(f"[{p.id_number}] {p.name} - {p.phone}")
    input("\nPresione Enter para continuar...")

def main():
    global patients
    patients = load_patients()
    
    while True:
        print_header("MENÚ PRINCIPAL")
        print("1. Registrar Paciente")
        print("2. Buscar Paciente")
        print("3. Ver Todos los Pacientes")
        print("4. Salir")
        
        option = input("\nSeleccione una opción: ").strip()
        
        if option == '1':
            register_patient()
        elif option == '2':
            search_patient()
        elif option == '3':
            list_patients()
        elif option == '4':
            print("\n¡Hasta luego!")
            sys.exit()
        else:
            input("\nOpción inválida. Presione Enter...")

if __name__ == "__main__":
    main()
