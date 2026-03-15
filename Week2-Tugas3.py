import sys
from PySide6.QtWidgets import *
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class LoginForm(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login")
        self.setFixedWidth(380)

        self.setStyleSheet("""
        QWidget{
            background-color:#fff0f6;
            font-family:Arial;
        }

        QLineEdit{
            padding:6px;
            border:1px solid #ff99c8;
            border-radius:6px;
            background:white;
        }

        QPushButton{
            padding:6px;
            border-radius:6px;
            font-weight:bold;
        }

        QPushButton#loginBtn{
            background-color:#ff80b5;
            color:white;
        }

        QPushButton#loginBtn:hover{
            background-color:#ff5fa2;
        }

        QPushButton#resetBtn{
            background-color:#b0b0b0;
            color:white;
        }

        QLabel#title{
            background:#c084d4;
            color:white;
            padding:10px;
            border-radius:6px;
            font-weight:bold;
            font-size:16px;
        }

        QLabel#message{
            padding:8px;
            border-radius:6px;
        }
        """)

        self.title = QLabel("LOGIN")
        self.title.setObjectName("title")
        self.title.setAlignment(Qt.AlignCenter)

        self.username = QLineEdit()
        self.username.setPlaceholderText("Masukkan username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Masukkan password")
        self.password.setEchoMode(QLineEdit.Password)

        self.show_password = QCheckBox("Tampilkan Password")
        self.show_password.stateChanged.connect(self.toggle_password)

        self.login_btn = QPushButton("Login")
        self.login_btn.setObjectName("loginBtn")

        self.reset_btn = QPushButton("Reset")
        self.reset_btn.setObjectName("resetBtn")

        self.login_btn.clicked.connect(self.login)
        self.reset_btn.clicked.connect(self.reset_form)

        self.message = QLabel("")
        self.message.setObjectName("message")
        self.message.setWordWrap(True)

        layout = QVBoxLayout()

        layout.addWidget(self.title)

        layout.addWidget(QLabel("Username:"))
        layout.addWidget(self.username)

        layout.addWidget(QLabel("Password:"))
        layout.addWidget(self.password)

        layout.addWidget(self.show_password)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.login_btn)
        button_layout.addWidget(self.reset_btn)

        layout.addLayout(button_layout)

        layout.addWidget(self.message)

        self.setLayout(layout)

    def toggle_password(self):
        if self.show_password.isChecked():
            self.password.setEchoMode(QLineEdit.Normal)
        else:
            self.password.setEchoMode(QLineEdit.Password)

    def login(self):

        user = self.username.text()
        pw = self.password.text()

        if user == "admin" and pw == "12345":

            self.message.setText("Login berhasil! Selamat datang, admin.")
            self.message.setStyleSheet("""
            background:#d4edda;
            color:#155724;
            border:1px solid #28a745;
            padding:8px;
            border-radius:6px;
            """)

        else:

            self.message.setText("Login gagal! Username atau password salah.")
            self.message.setStyleSheet("""
            background:#f8d7da;
            color:#721c24;
            border:1px solid #dc3545;
            padding:8px;
            border-radius:6px;
            """)

    def reset_form(self):
        self.username.clear()
        self.password.clear()
        self.show_password.setChecked(False)
        self.message.setText("")


app = QApplication(sys.argv)
window = LoginForm()
window.show()
sys.exit(app.exec())