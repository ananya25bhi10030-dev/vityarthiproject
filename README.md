# vityarthiproject
 Project Title: SMART HEALTH MONITORING & APPOINTMENT MANAGEMENT  SYSTEM(SHAMS)
 
 Overview Of the Project:
 The Smart Health Monitoring & Appointment Management System (SHAMS) is an integrated platform designed to continuously monitor patient health using IoT sensors and provide seamless doctor appointment booking. It bridges the gap between patients and healthcare providers by enabling real-time health tracking, automated alerts, and an efficient appointment scheduling system.
SHAMS improves medical accessibility, reduces manual workload, and supports timely diagnosis through continuous monitoring.

Features:
Real-time Health Monitoring

Tracks heart rate, temperature, SPO2, etc. using IoT sensors

Instant data transmission to the cloud/server

🔹 Automated Alerts

Notifies patients/doctors when abnormal vitals are detected

🔹 Appointment Management

Book, reschedule, or cancel appointments

Check doctor availability

🔹 User Roles

Patient: View health logs, manage appointments, receive alerts

Doctor: View patient health data, confirm appointments

Admin: Manage system users, doctor schedules, and database

🔹 Dashboard Interface

Visual representation of health data

History logs and graphs

🔹 Secure Data Storage

Health records stored securely in a cloud/database

Technology/Tools Used:
IoT Hardware

ESP32 / Arduino

Temperature sensor (LM35/DHT11)

Heart rate sensor (Pulse Sensor MAX30100/MAX30102)

SPO2 sensor

Backend

 Python (Flask or Django)

REST APIs

Frontend

React / Flutter / HTML-CSS-JS

Database

MySQL / MongoDB

Other Tools

Git & GitHub

Postman (API testing)

Cloud server (Firebase/AWS optional)

Steps to install & run the project:
Clone the Repository
git clone https://github.com/your-username/SHAMS.git
cd SHAMS

2️⃣ Install Backend Dependencies

For Node.js:

cd backend
npm install


For Python (Flask):

pip install -r requirements.txt

3️⃣ Configure the Database

Create a database in MySQL/MongoDB

Update DB credentials in the config file

4️⃣ Run the Backend Server

Node:

npm start


Flask:

python app.py

5️⃣ Run Frontend

React:

cd frontend
npm install
npm start


Flutter:

flutter run

6️⃣ IoT Device Setup

Upload the Arduino/ESP32 code

Connect sensors

Update Wi-Fi credentials

Ensure server API URL is correct in code

Instructions for testing:
Test Real-time Monitoring

Power the IoT device

Check if vitals appear on the dashboard

✔ Test Alerts

Simulate abnormal values

Verify system sends alert notifications

✔ Test Appointment Booking

Login as patient

Book or cancel an appointment

Login as doctor to approve/reject

✔ Test API (Optional)

Use Postman to validate endpoints:

/login

/getHealthData

/bookAppointment


                                                                           

                               

