from triage_system import TriageSystem

def main() -> None:
    triage = TriageSystem()
    patients = [
        ("Alex", 3),
        ("John", 4),
        ("Michael", 2),
        ("Bob", 3),
        ("Melissa", 5),
        ("Jasmin", 2),
        ("Heather", 1),
        ("Andrew", 3)
        ]

    print(f"Adding patient...")
    for name, severity in patients:
        triage.add_patient(name, severity)
        print(f" Patient: {name} (Severity: {severity}) Added")

    print(f"Waiting Patients: {triage.size()}")

    next_patient = triage.peek_next()
    if next_patient:
        print(f"\nNext patient: {next_patient[0]} (Severity: {next_patient[1]})")

    print ("\nPatient Priority:")
    while not triage.is_empty():
        name, severity = triage.process_next()
        print(f"\n Current Patient: {name} (Severity {severity})")
        next_patient = triage.peek_next()
        if next_patient:
            print(f"Next patient: {next_patient[0]} (Severity: {next_patient[1]})")

if __name__ == "__main__":
    main()
