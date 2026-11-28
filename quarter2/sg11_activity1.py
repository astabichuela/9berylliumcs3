# defines parent class Patients
class Patient:
    # initializes
    def __init__(self, name, bill_amount):
        self.__name = name
        self.__bill_amount = bill_amount

    # methods defined
    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_bill_amount(self):
        return self.__bill_amount

    def set_bill_amount(self, bill_amount):
        self.__bill_amount = bill_amount

    def calculate_bill(self):
        return self.__bill_amount

    def display_patient_type(self):
        print("Patient Type: Regular Patient")

# defines class for senior patient that inherits methods from the parent class
class Senior_Patient(Patient):
    def calculate_bill(self):
        return self.get_bill_amount() * 0.80 # 20% discount for senior patients

    def diplay_patient_type(self):
        print("Patient Type: Senior Patient")

# defines class for philhealth patients that inherits methods from the parent class
class Philhealth_Patient(Patient):
    def calculate_bill(self):
        return self.get_bill_amount() * 0.85 # 15% discount for philhealth patients

    def display_patient_type(self):
        print("Patient Type: Philhealth Patient")

# object/patients variables
patient1 = Patient("Juan Dela Cruz", 15000.00)
senior1 = Senior_Patient("Maria Santos", 15000.00)
philhealth1 = Philhealth_Patient("Pedro Reyes", 15000.00)

# prints the output for the patients with and without discounts
print("Hospital Billing System")
print("-----------------------")

# for the output of normal patient
print(f"Patient Name: {patient1.get_name()}")
patient1.display_patient_type()
print(f"Original Bill: ₱{patient1.get_bill_amount():.2f}")
print(f"Final Bill: ₱{patient1.calculate_bill():.2f}")
print()

# for the output of the senior citizen patient
print(f"Patient Name: {senior1.get_name()}")
senior1.display_patient_type()
print(f"Original Bill: ₱{senior1.get_bill_amount():.2f}")
print(f"Final Bill: ₱{senior1.calculate_bill():.2f}")
print()

# for the output of the philhealth patient
print(f"Patient Name: {philhealth1.get_name()}")
philhealth1.display_patient_type()
print(f"Original Bill: ₱{philhealth1.get_bill_amount():.2f}")
print(f"Final Bill: ₱{philhealth1.calculate_bill():.2f}")
print()


