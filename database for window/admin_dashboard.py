from PyQt5.QtWidgets import QWidget, QPushButton, QLabel, QApplication
from patient_window import PatientWindow
from appointment_window import AppointmentWindow
from doctor_window import DoctorWindow

class AdminDashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dental Clinic - Admin Dashboard")

        # ----- Auto-size window (half of screen) -----
        screen = QApplication.primaryScreen().geometry()
        sw, sh = screen.width(), screen.height()

        ww, wh = sw // 2, sh // 2
        x, y = (sw - ww) // 2, (sh - wh) // 2
        self.setGeometry(x, y, ww, wh)

        # ----- UI -----
        title = QLabel("Welcome, Admin!", self)
        title.move(ww // 2 - 60, 40)

        btn_doctor = QPushButton("Manage Doctors", self)
        btn_doctor.setFixedWidth(160)
        btn_doctor.move(ww // 2 - 80, 100)
        btn_doctor.clicked.connect(self.open_doctor_window)

        btn_patient = QPushButton("Manage Patients", self)
        btn_patient.setFixedWidth(160)
        btn_patient.move(ww // 2 - 80, 160)
        btn_patient.clicked.connect(self.open_patient_window)

        btn_appointment = QPushButton("Manage Appointments", self)
        btn_appointment.setFixedWidth(160)
        btn_appointment.move(ww // 2 - 80, 220)
        btn_appointment.clicked.connect(self.open_appointment_window)

    def open_doctor_window(self):
        self.doctor_window = DoctorWindow()
        self.doctor_window.show()

    def open_patient_window(self):
        self.patient_window = PatientWindow()
        self.patient_window.show()

    def open_appointment_window(self):
        self.appointment_window = AppointmentWindow()
        self.appointment_window.show()
