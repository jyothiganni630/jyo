class Patient:
    def __init__(self, patient_id, name, age, phone, token):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.phone = phone
        self.token = token
        self.status = "Waiting"
 
 
class Hospital:
    def __init__(self):
        self.patients = {}
        self.queue = []
        self.completed = []
        self.next_id = 1
        self.next_token = 1
 
    def register_patient(self):
        name = input("Enter patient name: ")
        age = input("Enter patient age: ")
        phone = input("Enter phone number: ")
 
        patient = Patient(self.next_id, name, age, phone, self.next_token)
        self.patients[self.next_id] = patient
        self.queue.append(self.next_id)
 
        print("Patient registered successfully!")
        print("Patient ID:", self.next_id)
        print("Token Number:", self.next_token)
 
        self.next_id += 1
        self.next_token += 1
 
    def show_queue(self):
        if not self.queue:
            print("No patients are waiting.")
            return
 
        print("--- Waiting Patients ---")
        for patient_id in self.queue:
            p = self.patients[patient_id]
            print("Token:", p.token, "| Name:", p.name, "| Age:", p.age)
 
    def call_patient(self):
        if not self.queue:
            print("No patients waiting.")
            return
 
        patient_id = self.queue.pop(0)
        patient = self.patients[patient_id]
        patient.status = "Completed"
        self.completed.append(patient_id)
 
        print("Now consulting:", patient.name)
        print("Token Number:", patient.token)
 
    def search_patient(self):
        patient_id = input("Enter Patient ID: ")
 
        if not patient_id.isdigit():
            print("Please enter a valid numeric ID.")
            return
 
        patient = self.patients.get(int(patient_id))
 
        if patient:
            print("Name:", patient.name)
            print("Age:", patient.age)
            print("Phone:", patient.phone)
            print("Token:", patient.token)
            print("Status:", patient.status)
        else:
            print("Patient not found.")
 
    def show_completed(self):
        if not self.completed:
            print("No consultations completed yet.")
            return
 
        print("--- Completed Consultations ---")
        for patient_id in self.completed:
            p = self.patients[patient_id]
            print("Token:", p.token, "| Name:", p.name)
 
 
def main():
    hospital = Hospital()
 
    while True:
        print("\n===== HOSPITAL TOKEN SYSTEM =====")
        print("1. Register Patient")
        print("2. Display Waiting Queue")
        print("3. Call Next Patient")
        print("4. Search Patient")
        print("5. Show Completed Consultations")
        print("6. Exit")
 
        choice = input("Enter your choice: ")
 
        if choice == "1":
            hospital.register_patient()
        elif choice == "2":
            hospital.show_queue()
        elif choice == "3":
            hospital.call_patient()
        elif choice == "4":
            hospital.search_patient()
        elif choice == "5":
            hospital.show_completed()
        elif choice == "6":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice. Try again.")
 
 
if __name__ == "__main__":
    main()
