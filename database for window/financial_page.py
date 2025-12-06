from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QComboBox,
    QTableWidget, QTableWidgetItem, QHeaderView, QLineEdit, QMessageBox,
    QScrollArea, QFrame, QFileDialog
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from db_connection import get_connection  # must return sqlite3 connection

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

class FinancialWindow(QWidget):
    def __init__(self, doctor_id):
        super().__init__()
        self.doctor_id = doctor_id
        self.setWindowTitle("Financial Overview")
        self.setMinimumSize(1100, 750)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content = QWidget()
        scroll.setWidget(content)

        self.main_layout = QVBoxLayout(content)
        self.main_layout.setContentsMargins(15, 15, 15, 15)
        self.main_layout.setSpacing(15)

        # Title
        title = QLabel("💰 Financial Dashboard")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(title)

        # Patient Summary
        summary_frame = QFrame()
        summary_frame.setStyleSheet("""
            QFrame {background:#f7f9fc; border:1px solid #d0d0d0; border-radius:12px; padding:20px;}
        """)
        summary_layout = QVBoxLayout(summary_frame)
        header = QLabel("📊 Patient Financial Summary")
        header.setFont(QFont("Arial", 18, QFont.Bold))
        summary_layout.addWidget(header)

        self.lbl_total_income = QLabel()
        self.lbl_total_discount = QLabel()
        self.lbl_remaining = QLabel()
        self.lbl_net_income = QLabel()
        for lbl in [self.lbl_total_income, self.lbl_total_discount, self.lbl_remaining, self.lbl_net_income]:
            lbl.setFont(QFont("Arial", 14))
            lbl.setStyleSheet("color:#2c3e50; padding:4px 0;")
            summary_layout.addWidget(lbl)

        self.main_layout.addWidget(summary_frame)

        # Expenses Section
        exp_frame = QFrame()
        exp_frame.setStyleSheet("""
            QFrame {background:#ffffff; border:1px solid #cccccc; border-radius:12px; padding:20px;}
        """)
        exp_layout = QVBoxLayout(exp_frame)
        exp_title = QLabel("🧾 Doctor Expenses")
        exp_title.setFont(QFont("Arial", 18, QFont.Bold))
        exp_layout.addWidget(exp_title)

        add_exp_layout = QHBoxLayout()
        self.exp_desc = QLineEdit()
        self.exp_desc.setPlaceholderText("Description (Rent, Tools, Salary...)")
        self.exp_amount = QLineEdit()
        self.exp_amount.setPlaceholderText("Amount")
        btn_add_exp = QPushButton("➕ Add")
        btn_add_exp.setStyleSheet("background:#27ae60; color:white; padding:8px; border-radius:6px;")
        btn_add_exp.clicked.connect(self.add_expense)
        add_exp_layout.addWidget(self.exp_desc)
        add_exp_layout.addWidget(self.exp_amount)
        add_exp_layout.addWidget(btn_add_exp)
        exp_layout.addLayout(add_exp_layout)

        # Expense Table
        self.exp_table = QTableWidget()
        self.exp_table.setColumnCount(4)
        self.exp_table.setHorizontalHeaderLabels(["ID", "Description", "Amount", "Date"])
        self.exp_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        exp_layout.addWidget(self.exp_table)

        self.lbl_total_expenses = QLabel("Total Expenses: $0")
        self.lbl_total_expenses.setFont(QFont("Arial", 14))
        self.lbl_total_expenses.setStyleSheet("color:#c0392b; font-weight:bold;")
        exp_layout.addWidget(self.lbl_total_expenses)

        self.main_layout.addWidget(exp_frame)

        # Month/Year Filter
        calc_frame = QFrame()
        calc_frame.setStyleSheet("""
            QFrame {background:#eef2f7; border:1px solid #c0c0c0; border-radius:12px; padding:20px;}
        """)
        calc_layout = QVBoxLayout(calc_frame)

        calc_title = QLabel("📅 Monthly & Yearly Calculation")
        calc_title.setFont(QFont("Arial", 18, QFont.Bold))
        calc_layout.addWidget(calc_title)

        filter_layout = QHBoxLayout()
        self.cmb_month = QComboBox()
        self.cmb_month.addItems(["All"] + [f"{i:02d}" for i in range(1, 13)])
        self.cmb_year = QComboBox()
        self.cmb_year.addItems(["All"] + [str(i) for i in range(2020, 2035)])
        btn_calc = QPushButton("Calculate")
        btn_calc.setStyleSheet("background:#2980b9; color:white; padding:8px; border-radius:6px;")
        btn_calc.clicked.connect(self.calculate_period)
        filter_layout.addWidget(self.cmb_month)
        filter_layout.addWidget(self.cmb_year)
        filter_layout.addWidget(btn_calc)
        calc_layout.addLayout(filter_layout)

        # Period summary labels
        self.lbl_income_period = QLabel("Income: $0")
        self.lbl_expense_period = QLabel("Expenses: $0")
        self.lbl_profit_period = QLabel("Profit: $0")
        for lbl in [self.lbl_income_period, self.lbl_expense_period, self.lbl_profit_period]:
            lbl.setFont(QFont("Arial", 15))
            calc_layout.addWidget(lbl)

        # PDF Export Button
        btn_export_pdf = QPushButton("📄 Export Financial PDF")
        btn_export_pdf.setStyleSheet("background:#8e44ad; color:white; padding:10px; border-radius:8px;")
        btn_export_pdf.clicked.connect(self.export_financial_pdf)
        calc_layout.addWidget(btn_export_pdf)

        self.main_layout.addWidget(calc_frame)

        # Load initial data
        self.load_patient_summary()
        self.load_expenses()

        # Set scroll
        main = QVBoxLayout(self)
        main.addWidget(scroll)

    # -----------------------------
    # DATABASE FUNCTIONS
    # -----------------------------
    def load_patient_summary(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT SUM(paid_amount), SUM(discount_percent), SUM(remaining_amount) FROM patients")
        total_income, total_discount, total_remaining = cur.fetchone()
        total_income = total_income or 0
        total_discount = total_discount or 0
        total_remaining = total_remaining or 0
        net_income = total_income - total_discount
        self.lbl_total_income.setText(f"Total Paid: {total_income:.2f}")
        self.lbl_total_discount.setText(f"Total Discount: {total_discount:.2f}")
        self.lbl_remaining.setText(f"Remaining: {total_remaining:.2f}")
        self.lbl_net_income.setText(f"Net Income: {net_income:.2f}")
        cur.close()
        conn.close()

    def load_expenses(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id, description, amount, created_at FROM expenses ORDER BY created_at DESC")
        rows = cur.fetchall()
        self.exp_table.setRowCount(len(rows))
        total = 0
        for r, row in enumerate(rows):
            total += row[2]
            for c, val in enumerate(row):
                self.exp_table.setItem(r, c, QTableWidgetItem(str(val)))
        self.lbl_total_expenses.setText(f"Total Expenses: {total:.2f}")
        cur.close()
        conn.close()

    def add_expense(self):
        desc = self.exp_desc.text().strip()
        amount = self.exp_amount.text().strip()
        if not desc or not amount:
            QMessageBox.warning(self, "Error", "Please fill all fields.")
            return
        try:
            amount = float(amount)
        except:
            QMessageBox.warning(self, "Error", "Amount must be a number.")
            return
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO expenses(description, amount, created_at) VALUES (?, ?, CURRENT_TIMESTAMP)", (desc, amount))
        conn.commit()
        cur.close()
        conn.close()
        self.exp_desc.clear()
        self.exp_amount.clear()
        self.load_expenses()

    def calculate_period(self):
        month = self.cmb_month.currentText()
        year = self.cmb_year.currentText()
        conn = get_connection()
        cur = conn.cursor()

        filter_sql = []
        params = []

        if year != "All":
            filter_sql.append("strftime('%Y', created_at) = ?")
            params.append(year)
        if month != "All":
            filter_sql.append("strftime('%m', created_at) = ?")
            params.append(month)

        filter_str = f"WHERE {' AND '.join(filter_sql)}" if filter_sql else ""

        # Income
        cur.execute(f"SELECT SUM(paid_amount) FROM patients {filter_str}", params)
        income = cur.fetchone()[0] or 0

        # Expenses
        cur.execute(f"SELECT SUM(amount) FROM expenses {filter_str}", params)
        expenses = cur.fetchone()[0] or 0

        profit = income - expenses
        self.lbl_income_period.setText(f"Income: {income:.2f}")
        self.lbl_expense_period.setText(f"Expenses: {expenses:.2f}")
        self.lbl_profit_period.setText(f"Profit: {profit:.2f}")
        cur.close()
        conn.close()

    # -----------------------------
    # EXPORT PDF
    # -----------------------------
    def export_financial_pdf(self):
        try:
            month = self.cmb_month.currentText()
            year = self.cmb_year.currentText()
            conn = get_connection()
            cur = conn.cursor()

            # Filter for period
            filter_sql = []
            params = []
            if year != "All":
                filter_sql.append("strftime('%Y', created_at) = ?")
                params.append(year)
            if month != "All":
                filter_sql.append("strftime('%m', created_at) = ?")
                params.append(month)
            filter_str = f"WHERE {' AND '.join(filter_sql)}" if filter_sql else ""

            # Patient Summary
            cur.execute("SELECT SUM(paid_amount), SUM(discount_percent), SUM(remaining_amount) FROM patients")
            total_income, total_discount, total_remaining = cur.fetchone()
            total_income = total_income or 0
            total_discount = total_discount or 0
            total_remaining = total_remaining or 0
            net_income = total_income - total_discount

            # Period Income
            cur.execute(f"SELECT SUM(paid_amount) FROM patients {filter_str}", params)
            period_income = cur.fetchone()[0] or 0

            # Period Expenses
            cur.execute(f"SELECT id, description, amount, created_at FROM expenses {filter_str} ORDER BY created_at DESC", params)
            expenses_data = cur.fetchall()
            total_expenses = sum(row[2] for row in expenses_data)
            profit = period_income - total_expenses

            conn.close()

            # PDF Save
            file_path, _ = QFileDialog.getSaveFileName(self, "Save PDF", "financial_report.pdf", "PDF Files (*.pdf)")
            if not file_path:
                return

            pdf = SimpleDocTemplate(file_path, pagesize=A4)
            styles = getSampleStyleSheet()
            elements = []

            elements.append(Paragraph("<b>Financial Report</b>", styles["Title"]))
            elements.append(Spacer(1, 12))
            elements.append(Paragraph("<b>Patient Summary</b>", styles["Heading2"]))
            elements.append(Paragraph(f"Total Paid: {total_income:.2f}", styles["Normal"]))
            elements.append(Paragraph(f"Total Discount: {total_discount:.2f}", styles["Normal"]))
            elements.append(Paragraph(f"Remaining: {total_remaining:.2f}", styles["Normal"]))
            elements.append(Paragraph(f"Net Income: {net_income:.2f}", styles["Normal"]))
            elements.append(Spacer(1, 12))

            # Period summary
            period_text = "All Time" if month == "All" and year == "All" else f"{month}/{year}" if month != "All" else f"Year {year}"
            elements.append(Paragraph(f"<b>Summary for: {period_text}</b>", styles["Heading2"]))
            elements.append(Paragraph(f"Income: {period_income:.2f}", styles["Normal"]))
            elements.append(Paragraph(f"Total Expenses: {total_expenses:.2f}", styles["Normal"]))
            elements.append(Paragraph(f"Profit: {profit:.2f}", styles["Normal"]))
            elements.append(Spacer(1, 12))

            # Expenses Table
            if expenses_data:
                table_data = [["ID", "Description", "Amount", "Date"]]
                for row in expenses_data:
                    table_data.append([row[0], row[1], f"{row[2]:.2f}", str(row[3])])
                table = Table(table_data, colWidths=[50, 200, 100, 150])
                table.setStyle(TableStyle([
                    ('BACKGROUND', (0,0), (-1,0), colors.lightblue),
                    ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
                    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0,0), (-1,-1), 12),
                    ('GRID', (0,0), (-1,-1), 1, colors.grey),
                ]))
                elements.append(table)

            pdf.build(elements)
            QMessageBox.information(self, "Success", "Financial PDF created successfully!")

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
