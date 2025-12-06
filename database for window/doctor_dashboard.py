# import sqlite3
# from PyQt5.QtWidgets import (
#     QWidget, QLabel, QPushButton, QHBoxLayout, QVBoxLayout,
#     QLineEdit, QTableWidget, QTableWidgetItem, QHeaderView,
#     QStackedWidget, QFrame, QMessageBox, QFileDialog
# )
# from PyQt5.QtCore import Qt, QTimer

# from patient_window import PatientWindow
# from patient_detail_window import PatientDetailWindow
# from appointment_list_window import AppointmentListPage
# from financial_page import FinancialWindow


# # =========================
# #       DATABASE
# # =========================
# def get_connection():
#     # Change this path to where your SQLite DB is stored
#     return sqlite3.connect("dental_clinic.db")


# # =========================
# #       DOCTOR DASHBOARD
# # =========================
# class DoctorDashboard(QWidget):
#     def __init__(self, username):
#         super().__init__()
#         self.username = username
#         self.setWindowTitle(f"Dental Clinic - Dr. {username}")
#         self.setGeometry(200, 50, 1200, 700)
#         self.setMinimumSize(1800, 900)
#         self.setStyleSheet("background-color: #f4f6fa;")

#         self.doctor_id = self.get_doctor_id()

#         # MAIN LAYOUT
#         main_layout = QHBoxLayout(self)
#         main_layout.setContentsMargins(0, 0, 0, 0)

#         # ------------------- LEFT PANEL -------------------
#         left_panel = QFrame()
#         left_panel.setFixedWidth(300)
#         left_panel.setStyleSheet("""
#             QFrame { background-color: #2f4050; }
#             QLabel { color: white; font-size: 25px; padding-left: 15px; }
#             QPushButton {
#                 background-color: transparent;
#                 color: white;
#                 font-size: 25px;
#                 padding: 12px;
#                 text-align: left;
#                 border: none;
#             }
#             QPushButton:hover { background-color: #3c5065; }
#         """)

#         left_layout = QVBoxLayout(left_panel)
#         left_layout.setSpacing(15)

#         title = QLabel(f"Dr. {username}")
#         title.setStyleSheet("font-size: 35px; font-weight: bold;")
#         left_layout.addWidget(title)
#         left_layout.addSpacing(20)

#         # Menu Buttons
#         btn_patients = QPushButton("🧑‍⚕️  Patients")
#         btn_appointments = QPushButton("📅  Appointments")
#         btn_financial = QPushButton("💰  Financial")

#         left_layout.addWidget(btn_patients)
#         left_layout.addWidget(btn_appointments)
#         left_layout.addWidget(btn_financial)
#         left_layout.addStretch()

#         # ------------------- STACKED PAGES -------------------
#         self.stack = QStackedWidget()

#         # Patient Page
#         self.patient_page = self.create_patient_page()
#         self.stack.addWidget(self.patient_page)

#         self.timer = QTimer()
#         self.timer.timeout.connect(self.load_patients)
#         self.timer.start(1000)

#         # Appointment Page
#         self.appointment_page = AppointmentListPage(self.doctor_id)
#         self.stack.addWidget(self.appointment_page)

#         # Financial Page
#         self.financial_page = FinancialWindow(self.doctor_id)
#         self.stack.addWidget(self.financial_page)

#         # Add to main layout
#         main_layout.addWidget(left_panel)
#         main_layout.addWidget(self.stack)

#         # Connect buttons
#         btn_patients.clicked.connect(lambda: self.stack.setCurrentWidget(self.patient_page))
#         btn_appointments.clicked.connect(self.show_appointments)
#         btn_financial.clicked.connect(self.show_financial)

#     # ------------------- DOCTOR ID FUNCTION -------------------
#     def get_doctor_id(self):
#         conn = get_connection()
#         cur = conn.cursor()
#         cur.execute("SELECT id FROM doctors WHERE username=?", (self.username,))
#         result = cur.fetchone()
#         cur.close()
#         conn.close()
#         return result[0] if result else None

#     # ------------------- PAGE SWITCH FUNCTIONS -------------------
#     def show_appointments(self):
#         self.stack.setCurrentWidget(self.appointment_page)

#     def show_financial(self):
#         self.stack.setCurrentWidget(self.financial_page)

#     # ------------------- PATIENT PAGE -------------------
#     def create_patient_page(self):
#         page = QWidget()
#         layout = QVBoxLayout()
#         layout.setContentsMargins(20, 20, 20, 20)

#         # Search Box
#         self.patient_search = QLineEdit()
#         self.patient_search.setPlaceholderText("Search patient by name, phone, or email...")
#         self.patient_search.textChanged.connect(self.filter_patients)
#         layout.addWidget(self.patient_search)

#         # Table Container
#         table_container = QFrame()
#         table_container.setStyleSheet("background-color: white; border-radius: 20px; padding: 15px;")
#         table_layout = QVBoxLayout(table_container)

#         # Patient Table
#         self.patient_table = QTableWidget()
#         self.patient_table.setColumnCount(6)
#         self.patient_table.setHorizontalHeaderLabels(["ID", "Name", "Phone", "Email", "Age", "Created"])
#         self.patient_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
#         self.patient_table.setEditTriggers(QTableWidget.NoEditTriggers)
#         self.patient_table.cellDoubleClicked.connect(self.open_patient_detail)
#         self.patient_table.setMinimumWidth(1000)
#         self.patient_table.setMinimumHeight(1000)
#         self.patient_table.horizontalHeader().setFixedHeight(80)
#         self.patient_table.verticalHeader().setDefaultSectionSize(40)

#         table_layout.addWidget(self.patient_table)
#         layout.addWidget(table_container)

#         # Buttons Row
#         btn_row = QHBoxLayout()
#         btn_add = QPushButton("➕  Add Patient")
#         btn_edit = QPushButton("✏️  Edit")
#         btn_delete = QPushButton("🗑️  Delete")
#         btn_export = QPushButton("🖨️  Print / Export All")
#         for btn in [btn_add, btn_edit, btn_delete, btn_export]:
#             btn.setStyleSheet("background-color: #2b7cff; color: white; padding: 10px; font-size: 25px; border-radius: 10px;")
#             btn_row.addWidget(btn)

#         btn_add.clicked.connect(self.open_add_patient_window)
#         btn_edit.clicked.connect(self.edit_selected_patient)
#         btn_delete.clicked.connect(self.delete_selected_patient)
#         btn_export.clicked.connect(self.export_patients_pdf)

#         layout.addLayout(btn_row)
#         page.setLayout(layout)
#         self.load_patients()
#         return page


import os
from datetime import datetime
from PyQt5.QtCore import QTimer


from db_connection import get_connection


from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QHBoxLayout, QVBoxLayout,
    QLineEdit, QTableWidget, QTableWidgetItem, QHeaderView,
    QStackedWidget, QFrame, QMessageBox, QFileDialog
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal

# Import other windows
from patient_window import PatientWindow
from patient_detail_window import PatientDetailWindow
from appointment_list_window import AppointmentListPage
from financial_page import FinancialWindow

# ---------------------------
# DATABASE CONNECTION
# ---------------------------
# def get_connection():
#     return sqlite3.connect("dental_clinic.db")

from create_db import create_database
create_database()


# ---------------------------
# PDF EXPORT THREAD
# ---------------------------
class PDFExporter(QThread):
    finished = pyqtSignal(str)
    def __init__(self, file_path):
        super().__init__()
        self.file_path = file_path

    def run(self):
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
        from reportlab.lib.pagesizes import A4
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib.units import cm

        pdf = SimpleDocTemplate(self.file_path, pagesize=A4, rightMargin=25, leftMargin=25, topMargin=40, bottomMargin=25)
        elements = []

        styles = getSampleStyleSheet()
        title_style = styles["Title"]
        title_style.textColor = colors.HexColor("#1A4A9E")
        title_style.alignment = 1
        normal_style = styles["BodyText"]

        elements.append(Paragraph("🦷 Dental Clinic – Patient Report", title_style))
        elements.append(Paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}", normal_style))
        elements.append(Spacer(1, 20))

        # Prepare table header
        table_data = [["ID", "Name", "Phone", "Email", "Age", "Address", "Registered On"]]

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id, name, phone_number, email, age, COALESCE(address,''), created_at FROM patients ORDER BY id")
        rows = cur.fetchall()
        for row in rows:
            table_data.append(list(map(str, row)))
        cur.close()
        conn.close()

        # Build PDF table
        patient_table = Table(table_data, colWidths=[1.5*cm, 4*cm, 3*cm, 5*cm, 1.5*cm, 5*cm, 3*cm])
        patient_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1A4A9E")),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
            ('FONTSIZE', (0,0), (-1,0), 12),
            ('BOX', (0,0), (-1,-1), 0.5, colors.grey),
            ('INNERGRID', (0,0), (-1,-1), 0.25, colors.grey),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('ROWBACKGROUNDS', (1,1), (-1,-1), [colors.whitesmoke, colors.lightgrey])
        ]))
        elements.append(patient_table)

        # Build PDF
        pdf.build(elements)
        self.finished.emit(self.file_path)

# ---------------------------
# DOCTOR DASHBOARD
# ---------------------------
class DoctorDashboard(QWidget):
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.setWindowTitle(f"Dental Clinic - Dr. {username}")
        self.setGeometry(200, 50, 1200, 700)
        self.setMinimumSize(1200, 700)
        self.setStyleSheet("background-color: #f4f6fa;")

        self.doctor_id = self.get_doctor_id()
        self.page_size = 50
        self.current_page = 0
        self.total_patients = self.get_total_patients()

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # ------------------- LEFT PANEL -------------------
        left_panel = QFrame()
        left_panel.setFixedWidth(300)
        left_panel.setStyleSheet("""
            QFrame { background-color: #2f4050; }
            QLabel { color: white; font-size: 25px; padding-left: 15px; }
            QPushButton {
                background-color: transparent;
                color: white;
                font-size: 25px;
                padding: 12px;
                text-align: left;
                border: none;
            }
            QPushButton:hover { background-color: #3c5065; }
        """)
        left_layout = QVBoxLayout(left_panel)
        left_layout.setSpacing(15)

        title = QLabel(f"Dr. {username}")
        title.setStyleSheet("font-size: 35px; font-weight: bold;")
        left_layout.addWidget(title)
        left_layout.addSpacing(20)

        btn_patients = QPushButton("🧑‍⚕️  Patients")
        btn_appointments = QPushButton("📅  Appointments")
        btn_financial = QPushButton("💰  Financial")
        for btn in [btn_patients, btn_appointments, btn_financial]:
            left_layout.addWidget(btn)
        left_layout.addStretch()

        btn_logout = QPushButton("🚪  Logout")
        btn_logout.setStyleSheet("color: red; font-size: 22px; padding: 12px;")
        btn_logout.clicked.connect(self.logout)

        left_layout.addWidget(btn_logout)


        # ------------------- STACKED PAGES -------------------
        self.stack = QStackedWidget()
        self.patient_page = self.create_patient_page()
        self.appointment_page = AppointmentListPage(self.doctor_id)
        self.financial_page = FinancialWindow(self.doctor_id)
        self.stack.addWidget(self.patient_page)
        self.stack.addWidget(self.appointment_page)
        self.stack.addWidget(self.financial_page)

        main_layout.addWidget(left_panel)
        main_layout.addWidget(self.stack)

        btn_patients.clicked.connect(lambda: self.stack.setCurrentWidget(self.patient_page))
        btn_appointments.clicked.connect(lambda: self.stack.setCurrentWidget(self.appointment_page))
        btn_financial.clicked.connect(lambda: self.stack.setCurrentWidget(self.financial_page))

        self.load_patients()

    # ------------------- DOCTOR ID -------------------
    def get_doctor_id(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id FROM doctors WHERE username=?", (self.username,))
        result = cur.fetchone()
        cur.close()
        conn.close()
        return result[0] if result else None

    # ------------------- PATIENT PAGE -------------------
    def create_patient_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)

        self.patient_search = QLineEdit()
        self.patient_search.setPlaceholderText("Search patient by name, phone, or email...")
        self.patient_search.textChanged.connect(self.search_patients)
        layout.addWidget(self.patient_search)

        table_container = QFrame()
        table_container.setStyleSheet("background-color: white; border-radius: 20px; padding: 15px;")
        table_layout = QVBoxLayout(table_container)
        self.patient_table = QTableWidget()
        self.patient_table.setColumnCount(6)
        self.patient_table.setHorizontalHeaderLabels(["ID", "Name", "Phone", "Email", "Age", "Created"])
        self.patient_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.patient_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.patient_table.cellDoubleClicked.connect(self.open_patient_detail)
        table_layout.addWidget(self.patient_table)
        layout.addWidget(table_container)

        # Pagination
        pagination_row = QHBoxLayout()
        self.btn_prev = QPushButton("⬅ Previous")
        self.btn_next = QPushButton("Next ➡")
        self.btn_prev.clicked.connect(self.prev_page)
        self.btn_next.clicked.connect(self.next_page)
        pagination_row.addWidget(self.btn_prev)
        pagination_row.addWidget(self.btn_next)
        layout.addLayout(pagination_row)

        # Action Buttons
        btn_row = QHBoxLayout()
        btn_add = QPushButton("➕  Add Patient")
        btn_edit = QPushButton("✏️  Edit")
        btn_delete = QPushButton("🗑️  Delete")
        btn_export = QPushButton("🖨️  Export PDF")
        for btn in [btn_add, btn_edit, btn_delete, btn_export]:
            btn.setStyleSheet("background-color: #2b7cff; color: white; padding: 10px; font-size: 20px; border-radius: 10px;")
            btn_row.addWidget(btn)
        btn_add.clicked.connect(self.open_add_patient_window)
        btn_edit.clicked.connect(self.edit_selected_patient)
        btn_delete.clicked.connect(self.delete_selected_patient)
        btn_export.clicked.connect(self.export_patients_pdf)
        layout.addLayout(btn_row)

        return page

    # ------------------- PATIENT METHODS -------------------
    def get_total_patients(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM patients;")
        total = cur.fetchone()[0]
        cur.close()
        conn.close()
        return total

    def load_patients(self):
        offset = self.current_page * self.page_size
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT id, name, phone_number, email, age, created_at 
            FROM patients 
            ORDER BY id DESC 
            LIMIT ? OFFSET ?;
        """, (self.page_size, offset))

        self.timer = QTimer()
        self.timer.timeout.connect(self.load_patients)
        self.timer.start(1000) 
        rows = cur.fetchall()
        cur.close()
        conn.close()

        self.patient_table.setRowCount(len(rows))
        for row_i, row in enumerate(rows):
            for col_i, col in enumerate(row):
                self.patient_table.setItem(row_i, col_i, QTableWidgetItem(str(col)))

        self.btn_prev.setEnabled(self.current_page > 0)
        self.btn_next.setEnabled((self.current_page + 1) * self.page_size < self.total_patients)

    def next_page(self):
        if (self.current_page + 1) * self.page_size < self.total_patients:
            self.current_page += 1
            self.load_patients()

    def prev_page(self):
        if self.current_page > 0:
            self.current_page -= 1
            self.load_patients()

    def search_patients(self):
        val = self.patient_search.text().strip()
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT id, name, phone_number, email, age, created_at 
            FROM patients
            WHERE name LIKE ? OR phone_number LIKE ? OR email LIKE ?
            ORDER BY id DESC LIMIT ?;
        """, (f"%{val}%", f"%{val}%", f"%{val}%", self.page_size))
        rows = cur.fetchall()
        cur.close()
        conn.close()

        self.patient_table.setRowCount(len(rows))
        for row_i, row in enumerate(rows):
            for col_i, col in enumerate(row):
                self.patient_table.setItem(row_i, col_i, QTableWidgetItem(str(col)))

    # ------------------- ADD / EDIT / DELETE -------------------
    def open_add_patient_window(self):
        self.patient_window = PatientWindow()
        self.patient_window.show()
        self.patient_window.destroyed.connect(self.load_patients)

    def edit_selected_patient(self):
        row = self.patient_table.currentRow()
        if row < 0:
            return QMessageBox.warning(self, "Error", "Select a patient first.")
        patient_id = self.patient_table.item(row, 0).text()
        self.patient_window = PatientWindow(patient_id=patient_id)
        self.patient_window.show()
        self.patient_window.destroyed.connect(self.load_patients)

    def delete_selected_patient(self):
        row = self.patient_table.currentRow()
        if row < 0:
            return QMessageBox.warning(self, "Error", "Select a patient first.")
        patient_id = self.patient_table.item(row, 0).text()
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM patients WHERE id=?", (patient_id,))
        conn.commit()
        cur.close()
        conn.close()
        self.total_patients -= 1
        self.load_patients()

    def logout(self):
        # Stop auto-refresh timer if running
        try:
            self.timer.stop()
        except:
            pass

        from doctor_login_window import DoctorLoginWindow

        self.login_window = DoctorLoginWindow()
        self.login_window.show()
        self.close()



    # ------------------- PATIENT DETAIL -------------------
    def open_patient_detail(self, row, column):
        patient_id = int(self.patient_table.item(row, 0).text())
        self.detail_window = PatientDetailWindow(patient_id)
        self.detail_window.show()


    # ------------------- EXPORT PDF -------------------
    # def export_patients_pdf(self):
    #     options = QFileDialog.Options()
    #     options |= QFileDialog.DontUseNativeDialog   # <-- KEY FIX

    #     file_path, _ = QFileDialog.getSaveFileName(
    #         self,
    #         "Save Report As",
    #         "patients_report.pdf",
    #         "PDF Files (*.pdf)",
    #         options=options
    #     )

    #     if not file_path:
    #         return

    #     if not file_path.lower().endswith(".pdf"):
    #         file_path += ".pdf"

    #     # save PDF here
    #     self.pdf_thread = PDFExporter(file_path)
    #     self.pdf_thread.finished.connect(self.on_pdf_export_finished)
    #     self.pdf_thread.start()

    def export_patients_pdf(self):
        # FORCE NATIVE OS FILE DIALOG
        options = QFileDialog.Options()
        options |= QFileDialog.DontUseCustomDirectoryIcons  # Helps avoid non-native fallback

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Report As",
            "patients_report.pdf",
            "PDF Files (*.pdf)",
            options=options  # <-- DO NOT use DontUseNativeDialog
        )

        if not file_path:
            return

        if not file_path.lower().endswith(".pdf"):
            file_path += ".pdf"

        self.pdf_thread = PDFExporter(file_path)
        self.pdf_thread.finished.connect(self.on_pdf_export_finished)
        self.pdf_thread.start()

    def on_pdf_export_finished(self, file_path):
        print(f"PDF successfully saved at: {file_path}")  # Just print to console
        self.pdf_thread = None


