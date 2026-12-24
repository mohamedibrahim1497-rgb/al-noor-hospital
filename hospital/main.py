# Al Noor Hospital - Emergency System


class Emergency:
    def __init__(self, number, patient, severity):
        self.number = number
        self.patient = patient
        self.severity = severity   # from 1 to 5
        self.department = ""
        self.status = "New"
        self.priority = 0


class EmergencyWard(Emergency):
    def __init__(self, number, patient, severity):
        super().__init__(number, patient, severity)
        self.department = "Emergency Ward"


class ICU(Emergency):
    def __init__(self, number, patient, severity):
        super().__init__(number, patient, severity)
        self.department = "Intensive Care Unit"


class GeneralWard(Emergency):
    def __init__(self, number, patient, severity):
        super().__init__(number, patient, severity)
        self.department = "General Ward"


class EmergencyFactory:
    def create_emergency(self, choice, number, patient, severity):
        if choice == "1":
            return EmergencyWard(number, patient, severity)
        elif choice == "2":
            return ICU(number, patient, severity)
        elif choice == "3":
            return GeneralWard(number, patient, severity)
        else:
            return None


class EmergencyWardPriority:
    def calculate(self, severity):
        return severity + 2


class ICUPriority:
    def calculate(self, severity):
        return severity + 3


class GeneralPriority:
    def calculate(self, severity):
        return severity


class Doctor:
    def __init__(self, name):
        self.name = name

    def update(self, emergency):
        print("Doctor", self.name, ": request", emergency.number, "is", emergency.status)


class Manager:
    def __init__(self, name):
        self.name = name

    def update(self, emergency):
        print("Manager", self.name, ": request", emergency.number, "is", emergency.status)


class Hospital:
    def __init__(self):
        self.requests = []
        self.observers = []
        self.factory = EmergencyFactory()

    def add_observer(self, observer):
        self.observers.append(observer)

    def notify(self, emergency):
        for observer in self.observers:
            observer.update(emergency)

    def add_request(self, choice, patient, severity):
        number = len(self.requests) + 1
        emergency = self.factory.create_emergency(choice, number, patient, severity)
        if emergency is None:
            return None

        if choice == "1":
            strategy = EmergencyWardPriority()
        elif choice == "2":
            strategy = ICUPriority()
        else:
            strategy = GeneralPriority()

        emergency.priority = strategy.calculate(severity)
        self.requests.append(emergency)
        self.notify(emergency)
        return emergency

    def show_requests(self):
        if len(self.requests) == 0:
            print("No requests")
            return
        ordered = sorted(self.requests, key=lambda r: r.priority, reverse=True)
        for r in ordered:
            print(r.number, "|", r.patient, "|", r.department,
                  "| priority:", r.priority, "|", r.status)

    def resolve_request(self, number):
        for r in self.requests:
            if r.number == number and r.status != "Resolved":
                r.status = "Resolved"
                self.notify(r)
                return True
        return False



def main():
    hospital = Hospital()
    hospital.add_observer(Doctor("Ahmed"))
    hospital.add_observer(Manager("Sara"))

    while True:
        print("\n--- Al Noor Hospital ---")
        print("1. Add emergency request")
        print("2. Show requests")
        print("3. Resolve request")
        print("4. Exit")
        option = input("Choose: ")

        if option == "1":
            print("1. Emergency Ward  2. ICU  3. General Ward")
            choice = input("Department: ")
            patient = input("Patient name: ")
            severity = input("Severity (1-5): ")
            if choice not in ["1", "2", "3"] or patient == "" or severity not in ["1", "2", "3", "4", "5"]:
                print("Invalid input")
                continue
            hospital.add_request(choice, patient, int(severity))

        elif option == "2":
            hospital.show_requests()

        elif option == "3":
            number = input("Request number: ")
            if not number.isdecimal() or not hospital.resolve_request(int(number)):
                print("Request not found")

        elif option == "4":
            print("Goodbye")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()