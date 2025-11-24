import datetime

health_records = []

def add_health(user_id):
    date = datetime.date.today().strftime("%d-%b-%Y")
    bp = input("BP (e.g., 120/80): ")
    hr = int(input("Heart Rate: "))
    glucose = int(input("Glucose: "))
    temp = float(input("Temperature: "))
    health_records.append({
        "patient_id": user_id,
        "date": date,
        "bp": bp,
        "hr": hr,
        "glucose": glucose,
        "temp": temp
    })
    print("Health record added!")

def view_health(user_id):
    print("--- Health Records ---")
    for record in health_records:
        if record["patient_id"] == user_id:
            print(f"{record['date']} | BP:{record['bp']} | HR:{record['hr']} | Glucose:{record['glucose']} | Temp:{record['temp']}")

# Test
if __name__ == "__main__":
    user_id = 1
    while True:
        print("\n1.Add Health 2.View Health 3.Exit")
        choice = input("Choose: ")
        if choice == "1": add_health(user_id)
        elif choice == "2": view_health(user_id)
        elif choice == "3": break
