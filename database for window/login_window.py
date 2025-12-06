# from PyQt5.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QMessageBox
# import bcrypt
# import sqlite3
# from admin_dashboard import AdminDashboard

# # Adjust your SQLite connection function
# def get_connection():
#     return sqlite3.connect("dental_clinic.db")  # SQLite DB file

# class LoginWindow(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Dental Clinic - Admin Login")
#         self.setGeometry(500, 200, 350, 200)
#         self.setMinimumSize(1200, 700)

#         QLabel("Username:", self).move(30, 40)
#         self.username = QLineEdit(self)
#         self.username.move(120, 40)

#         QLabel("Password:", self).move(30, 80)
#         self.password = QLineEdit(self)
#         self.password.setEchoMode(QLineEdit.Password)
#         self.password.move(120, 80)

#         login_btn = QPushButton("Login", self)
#         login_btn.move(120, 130)
#         login_btn.clicked.connect(self.login)

#     def login(self):
#         user = self.username.text()
#         passwd = self.password.text()

#         conn = get_connection()
#         cur = conn.cursor()
#         cur.execute("SELECT password FROM admin WHERE username=?", (user,))
#         result = cur.fetchone()

#         if result and bcrypt.checkpw(passwd.encode(), result[0].encode()):
#             QMessageBox.information(self, "Login Successful", "Welcome Admin!")
#             self.hide()
#             self.dashboard = AdminDashboard()
#             self.dashboard.show()
#         else:
#             QMessageBox.warning(self, "Error", "Invalid Username or Password")

#         cur.close()
#         conn.close()

from PyQt5.QtCore import Qt  # Add this line at the top


from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton, QMessageBox,
    QVBoxLayout, QFormLayout, QHBoxLayout, QSpacerItem, QSizePolicy
)
import bcrypt
import sqlite3
from admin_dashboard import AdminDashboard

def get_connection():
    return sqlite3.connect("dental_clinic.db")  # SQLite DB file

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dental Clinic - Admin Login")
        self.setMinimumSize(600, 300)
        self.setup_ui()

    def setup_ui(self):
        # Main vertical layout
        main_layout = QVBoxLayout()

        # Spacer to push content to center vertically
        main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # Form layout for username and password
        form_layout = QFormLayout()
        self.username = QLineEdit()
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.Password)
        form_layout.addRow("Username:", self.username)
        form_layout.addRow("Password:", self.password)

        # Centering the form
        form_container = QWidget()
        form_container.setLayout(form_layout)
        form_container.setFixedWidth(300)

        main_layout.addWidget(form_container, alignment=Qt.AlignHCenter)

        # Login button
        login_btn = QPushButton("Login")
        login_btn.setFixedWidth(120)
        login_btn.clicked.connect(self.login)
        main_layout.addWidget(login_btn, alignment=Qt.AlignHCenter)

        # Spacer at bottom
        main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        self.setLayout(main_layout)

    def login(self):
        user = self.username.text()
        passwd = self.password.text()

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT password FROM admin WHERE username=?", (user,))
        result = cur.fetchone()

        if result and bcrypt.checkpw(passwd.encode(), result[0].encode()):
            QMessageBox.information(self, "Login Successful", "Welcome Admin!")
            self.hide()
            self.dashboard = AdminDashboard()
            self.dashboard.show()
        else:
            QMessageBox.warning(self, "Error", "Invalid Username or Password")

        cur.close()
        conn.close()
