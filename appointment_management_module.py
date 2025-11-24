appointments = []
users = [
    {"id": 1, "name": "John Doe", "role": "patient"},
    {"id": 2, "name": "Dr. Smith", "role": "doctor"}
]

def book_appointment(patient_id):
    print("Doctors Available:")
    for u in users:
        if u["role"] == "doctor":
            print(f"ID:{u['id']} Name:{u['name']}")
    doctor_id = int(input("Enter Doctor ID: "))
    date = input("Date (DD-MM-YYYY): ")
    app_id = len(appointments)+1
    appointments.append({
        "id": app_id,
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "date": date,
        "status": "Pending"
    })
    print(f"Appointment Booked! ID:{app_id} Status: Pending")

def view_appointments(user):
    print(f"--- Appointments for {user['name']} ---")
    for app in appointments:
        if user["role"]=="patient" and app["patient_id"]==user["id"]:
            doctor = next(u for u in users if u["id"]==app["doctor_id"])
            print(f"ID:{app['id']} Doctor:{doctor['name']} Date:{app['date']} Status:{app['status']}")
        elif user["role"]=="doctor" and app["doctor_id"]==user["id"]:
            patient = next(u for u in users if u["id"]==app["patient_id"])
            print(f"ID:{app['id']} Patient:{patient['name']} Date:{app['date']} Status:{app['status']}")

def manage_appointments(doctor):
    for app in appointments:
        if app["doctor_id"]==doctor["id"] and app["status"]=="Pending":
            patient = next(u for u in users if u["id"]==app["patient_id"])
            action = input(f"Approve/Reject appointment ID {app['id']} with {patient['name']} (A/R): ").upper()
            app["status"] = "Approved" if action=="A" else "Rejected"
            print(f"Appointment ID {app['id']} {app['status']}")

# Test
if __name__ == "__main__":
    patient = users[0]
    doctor = users[1]
    while True:
        print("\n1.Book Appointment (Patient)\n2.View Appointments\n3.Manage Appointments (Doctor)\n4.Exit")
        choice = input("Choose: ")
        if choice=="1": book_appointment(patient["id"])
        elif choice=="2": view_appointments(patient); view_appointments(doctor)
        elif choice=="3": manage_appointments(doctor)
        elif choice=="4": break
