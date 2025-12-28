import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QVBoxLayout, QLineEdit, QMessageBox
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt


class BankingSystem(QWidget):
    def __init__(self):
        super().__init__()
        self.balance = 0.0
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Simple Banking System")
        self.setFixedSize(350, 300)

        layout = QVBoxLayout()

        self.balance_label = QLabel("Balance: ₹0.00")
        self.balance_label.setFont(QFont("Arial", 16))
        self.balance_label.setAlignment(Qt.AlignCenter)

        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Enter amount")
        self.amount_input.setFont(QFont("Arial", 12))

        deposit_btn = QPushButton("Deposit")
        withdraw_btn = QPushButton("Withdraw")
        check_btn = QPushButton("Check Balance")

        deposit_btn.clicked.connect(self.deposit)
        withdraw_btn.clicked.connect(self.withdraw)
        check_btn.clicked.connect(self.check_balance)

        layout.addWidget(self.balance_label)
        layout.addWidget(self.amount_input)
        layout.addWidget(deposit_btn)
        layout.addWidget(withdraw_btn)
        layout.addWidget(check_btn)

        self.setLayout(layout)

    def deposit(self):
        try:
            amount = float(self.amount_input.text())
            if amount <= 0:
                raise ValueError
            self.balance += amount
            self.update_balance()
            QMessageBox.information(self, "Success", "Amount deposited successfully!")
        except ValueError:
            QMessageBox.warning(self, "Error", "Enter a valid positive amount.")
        self.amount_input.clear()

    def withdraw(self):
        try:
            amount = float(self.amount_input.text())
            if amount <= 0:
                raise ValueError
            if amount > self.balance:
                QMessageBox.warning(self, "Error", "Insufficient balance.")
            else:
                self.balance -= amount
                self.update_balance()
                QMessageBox.information(self, "Success", "Amount withdrawn successfully!")
        except ValueError:
            QMessageBox.warning(self, "Error", "Enter a valid positive amount.")
        self.amount_input.clear()

    def check_balance(self):
        QMessageBox.information(
            self, "Balance",
            f"Your current balance is ₹{self.balance:.2f}"
        )

    def update_balance(self):
        self.balance_label.setText(f"Balance: ₹{self.balance:.2f}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BankingSystem()
    window.show()
    sys.exit(app.exec())
