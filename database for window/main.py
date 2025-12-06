

# # ---------------- Main Window ----------------


# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QPushButton
# from login_window import LoginWindow         # Admin login window
# from doctor_login_window import DoctorLoginWindow  # Doctor login window
# from create_db import create_database        # Our database creation script



# from auth_token import load_session
# from doctor_dashboard import DoctorDashboard
# from doctor_login_window import DoctorLoginWindow

# # ---------------- Main Window ----------------
# class MainWindow(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Dental Clinic - Choose Role")

#         # Make window half of the screen and center it
#         screen = QApplication.primaryScreen().geometry()
#         sw, sh = screen.width(), screen.height()
#         ww, wh = sw // 2, sh // 2
#         x, y = (sw - ww) // 2, (sh - wh) // 2
#         self.setGeometry(x, y, ww, wh)

#         # Buttons centered relative to new window size
#         btn_x = ww // 2 - 60

#         admin_btn = QPushButton("Admin Login", self)
#         admin_btn.move(btn_x, 100)
#         admin_btn.clicked.connect(self.open_admin_login)

#         doctor_btn = QPushButton("Doctor Login", self)
#         doctor_btn.move(btn_x, 180)
#         doctor_btn.clicked.connect(self.open_doctor_login)

#     def open_admin_login(self):
#         self.admin = LoginWindow()
#         self.admin.show()
#         self.hide()

#     # def open_doctor_login(self):
#     #     self.doctor = DoctorLoginWindow()
#     #     self.doctor.show()
#     #     self.hide()


#     def open_doctor_login(self):
#         username = load_session()
#         if username:
#             # AUTO LOGIN
#             self.dashboard = DoctorDashboard(username)
#             self.dashboard.show()
#             self.hide()
#         else:
#             self.doctor = DoctorLoginWindow()
#             self.doctor.show()
#             self.hide()

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QMessageBox
from auth_token import token_exists, create_token, delete_token
from doctor_login_window import DoctorLoginWindow
from doctor_dashboard import DoctorDashboard
from login_window import LoginWindow  # Admin login window
from create_db import create_database


# ---------- ROLE SELECTION WINDOW ----------
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dental Clinic - Choose Role")

        # Screen size & center
        screen = QApplication.primaryScreen().geometry()
        sw, sh = screen.width(), screen.height()
        ww, wh = sw // 2, sh // 2
        x, y = (sw - ww) // 2, (sh - wh) // 2
        self.setGeometry(x, y, ww, wh)

        btn_x = ww // 2 - 60

        # Admin button
        admin_btn = QPushButton("Admin Login", self)
        admin_btn.move(btn_x, 100)
        admin_btn.clicked.connect(self.open_admin_login)

        # Doctor button
        doctor_btn = QPushButton("Doctor Login", self)
        doctor_btn.move(btn_x, 180)
        doctor_btn.clicked.connect(self.open_doctor_login)

    def open_admin_login(self):
        self.admin_window = LoginWindow()
        self.admin_window.show()
        self.hide()

    def open_doctor_login(self):
        self.doctor_window = DoctorLoginWindow()
        # Set a callback to save token after successful login
        self.doctor_window.login_success_callback = self.on_doctor_login_success
        self.doctor_window.show()
        self.hide()

    def on_doctor_login_success(self):
        # Save token for persistent login
        create_token()
        self.doctor_window.hide()
        self.dashboard = DoctorDashboard(self.doctor_window.username.text())
        self.dashboard.show()


# ---------- RUN APP ----------
if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Create database first time if not exists
    create_database()

    # Check token for persistent login
    if token_exists():
        # Auto login doctor dashboard
        from db_connection import get_connection
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT username FROM doctors LIMIT 1")
        doctor = cur.fetchone()
        cur.close()
        conn.close()

        if doctor:
            dashboard = DoctorDashboard(doctor[0])
            dashboard.show()
        else:
            # Token exists but no doctor → fallback to role selection
            window = MainWindow()
            window.show()
    else:
        # First run or no token → role selection
        window = MainWindow()
        window.show()

    sys.exit(app.exec_())

