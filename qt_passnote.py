#!/usr/bin/env python3
import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QMainWindow, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QStackedWidget, QTableWidget,
    QTableWidgetItem, QMessageBox, QCheckBox, QHeaderView
)
from PySide6.QtCore import Qt


class PassNoteWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PassNote - Password Notebook")
        self.resize(800, 600)

        self.passwords = [
            ("Gmail", "gmailpass123"),
            ("GitHub", "githubpass456"),
            ("Bank", "bankpass789"),
        ]

        container = QWidget()
        container_layout = QVBoxLayout(container)

        # Nav buttons
        nav = QHBoxLayout()
        self.view_btn = QPushButton("View Passwords")
        self.add_btn = QPushButton("Add Password")
        self.view_btn.clicked.connect(self.show_view)
        self.add_btn.clicked.connect(self.show_add)
        nav.addWidget(self.view_btn)
        nav.addWidget(self.add_btn)
        nav.addStretch(1)
        container_layout.addLayout(nav)

        # Stacked pages
        self.pages = QStackedWidget()
        container_layout.addWidget(self.pages)

        # View page
        self.view_page = QWidget()
        view_layout = QVBoxLayout(self.view_page)

        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["Name", "Password", "Actions"])
        self.table.horizontalHeader().setStretchLastSection(False)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Fixed)
        self.table.setColumnWidth(2, 150)
        view_layout.addWidget(self.table)

        self.refresh_table()

        # Add page
        self.add_page = QWidget()
        add_layout = QVBoxLayout(self.add_page)

        # Name
        name_row = QHBoxLayout()
        name_row.addWidget(QLabel("Name:"))
        self.name_input = QLineEdit()
        name_row.addWidget(self.name_input)
        add_layout.addLayout(name_row)

        # Password
        pass_row = QHBoxLayout()
        pass_row.addWidget(QLabel("Password:"))
        self.pass_input = QLineEdit()
        self.pass_input.setEchoMode(QLineEdit.Password)
        pass_row.addWidget(self.pass_input)
        add_layout.addLayout(pass_row)

        # Show password
        self.show_cb = QCheckBox("Show password")
        self.show_cb.stateChanged.connect(self.toggle_show)
        add_layout.addWidget(self.show_cb, alignment=Qt.AlignLeft)

        # Buttons
        buttons = QHBoxLayout()
        self.save_btn = QPushButton("Save")
        self.clear_btn = QPushButton("Clear")
        self.save_btn.clicked.connect(self.save_password)
        self.clear_btn.clicked.connect(self.clear_form)
        buttons.addWidget(self.save_btn)
        buttons.addWidget(self.clear_btn)
        buttons.addStretch(1)
        add_layout.addLayout(buttons)

        # Add pages
        self.pages.addWidget(self.view_page)
        self.pages.addWidget(self.add_page)
        self.setCentralWidget(container)

        self.show_view()

    def refresh_table(self):
        self.table.setRowCount(0)
        for i, (name, password) in enumerate(self.passwords):
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            # Name column
            self.table.setItem(row, 0, QTableWidgetItem(name))
            
            # Password column (initially masked)
            password_item = QTableWidgetItem("*" * len(password))
            password_item.setData(Qt.UserRole, password)  # Store actual password
            self.table.setItem(row, 1, password_item)
            
            # Actions column
            actions_widget = QWidget()
            actions_layout = QHBoxLayout(actions_widget)
            actions_layout.setContentsMargins(2, 2, 2, 2)
            
            # Show/Hide button
            show_btn = QPushButton("👁️ Show")
            show_btn.setMaximumWidth(60)
            show_btn.clicked.connect(lambda checked, row=row: self.toggle_password_visibility(row))
            actions_layout.addWidget(show_btn)
            
            # Copy button
            copy_btn = QPushButton("📋 Copy")
            copy_btn.setMaximumWidth(60)
            copy_btn.clicked.connect(lambda checked, pwd=password: self.copy_password(pwd))
            actions_layout.addWidget(copy_btn)
            
            actions_layout.addStretch(1)
            self.table.setCellWidget(row, 2, actions_widget)

    def toggle_password_visibility(self, row):
        password_item = self.table.item(row, 1)
        actual_password = password_item.data(Qt.UserRole)
        
        if password_item.text() == "*" * len(actual_password):
            # Show password
            password_item.setText(actual_password)
            # Update button text
            actions_widget = self.table.cellWidget(row, 2)
            show_btn = actions_widget.findChild(QPushButton, "", Qt.FindDirectChildrenOnly)
            if show_btn and show_btn.text() == "👁️ Show":
                show_btn.setText("🙈 Hide")
        else:
            # Hide password
            password_item.setText("*" * len(actual_password))
            # Update button text
            actions_widget = self.table.cellWidget(row, 2)
            show_btn = actions_widget.findChild(QPushButton, "", Qt.FindDirectChildrenOnly)
            if show_btn and show_btn.text() == "🙈 Hide":
                show_btn.setText("👁️ Show")

    def copy_password(self, password):
        clipboard = QApplication.clipboard()
        clipboard.setText(password)
        QMessageBox.information(self, "Copied", "Password copied to clipboard!")

    def show_view(self):
        self.pages.setCurrentWidget(self.view_page)
        self.view_btn.setEnabled(False)
        self.add_btn.setEnabled(True)
        self.refresh_table()

    def show_add(self):
        self.pages.setCurrentWidget(self.add_page)
        self.view_btn.setEnabled(True)
        self.add_btn.setEnabled(False)

    def toggle_show(self, state):
        self.pass_input.setEchoMode(QLineEdit.Normal if self.show_cb.isChecked() else QLineEdit.Password)

    def save_password(self):
        name = self.name_input.text().strip()
        password = self.pass_input.text()
        if not name or not password:
            QMessageBox.warning(self, "Error", "Please fill in both fields")
            return
        # Update if exists
        for i, (n, p) in enumerate(self.passwords):
            if n.lower() == name.lower():
                self.passwords[i] = (name, password)
                QMessageBox.information(self, "Updated", f"Updated password for {name}")
                self.clear_form()
                self.show_view()
                return
        # Add new
        self.passwords.append((name, password))
        QMessageBox.information(self, "Saved", f"Added password for {name}")
        self.clear_form()
        self.show_view()

    def clear_form(self):
        self.name_input.clear()
        self.pass_input.clear()
        self.show_cb.setChecked(False)


def main():
    app = QApplication(sys.argv)
    win = PassNoteWindow()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
