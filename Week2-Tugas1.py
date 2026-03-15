import sys
from PySide6.QtWidgets import *
from PySide6.QtCore import Qt


class BiodataForm(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Form Biodata Mahasiswa")

        self.setFixedWidth(420)
        self.resize(420, 300)

        self.data_list = []

        self.setStyleSheet("""
        QWidget{
            background-color:#fff0f6;
            font-family:Arial;
        }

        QLineEdit, QComboBox{
            padding:6px;
            border:1px solid #ff99c8;
            border-radius:6px;
            background:white;
        }

        QPushButton{
            background-color:#ff80b5;
            color:white;
            border-radius:6px;
            padding:6px;
            font-weight:bold;
        }

        QPushButton:hover{
            background-color:#ff5fa2;
        }

        QLabel#judulHasil{
            font-weight:bold;
            font-size:14px;
        }

        QLabel#hasilBox{
            background:white;
            border:1px solid #ff99c8;
            border-radius:6px;
            padding:10px;
        }

        QComboBox::drop-down {
            width:25px;
            border:none;
        }
        """)

        self.nama = QLineEdit()
        self.nama.setPlaceholderText("Masukkan nama")

        self.nim = QLineEdit()
        self.nim.setPlaceholderText("Masukkan NIM")

        self.kelas = QLineEdit()
        self.kelas.setPlaceholderText("Masukkan kelas")

        self.jk = QComboBox()
        self.jk.addItem("Pilih Jenis Kelamin")
        self.jk.addItems(["Laki-laki", "Perempuan"])

        self.btn_tampil = QPushButton("Tampilkan")
        self.btn_reset = QPushButton("Reset")

        self.btn_tampil.clicked.connect(self.tampilkan_data)
        self.btn_reset.clicked.connect(self.reset_form)

        self.judul_hasil = QLabel("DATA BIODATA")
        self.judul_hasil.setObjectName("judulHasil")

        self.hasil = QLabel("")
        self.hasil.setObjectName("hasilBox")
        self.hasil.setAlignment(Qt.AlignTop)
        self.hasil.setWordWrap(True)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Nama Lengkap"))
        layout.addWidget(self.nama)

        layout.addWidget(QLabel("NIM"))
        layout.addWidget(self.nim)

        layout.addWidget(QLabel("Kelas"))
        layout.addWidget(self.kelas)

        layout.addWidget(QLabel("Jenis Kelamin"))
        layout.addWidget(self.jk)

        tombol_layout = QHBoxLayout()
        tombol_layout.addWidget(self.btn_tampil)
        tombol_layout.addWidget(self.btn_reset)

        layout.addLayout(tombol_layout)

        layout.addWidget(self.judul_hasil)
        layout.addWidget(self.hasil)

        self.setLayout(layout)

    def tampilkan_data(self):

        nama = self.nama.text()
        nim = self.nim.text()
        kelas = self.kelas.text()
        jk = self.jk.currentText()

        if nama == "" or nim == "" or kelas == "" or jk == "Pilih Jenis Kelamin":
            QMessageBox.warning(self, "Error", "Semua field harus diisi!")
            return

        data = f"""
Nama : {nama}
NIM  : {nim}
Kelas: {kelas}
Jenis Kelamin: {jk}
"""

        self.data_list.append(data)

        hasil_text = ""

        for i, d in enumerate(self.data_list, start=1):
            hasil_text += f"\nData {i}\n{d}"

        self.hasil.setText(hasil_text)

        self.nama.clear()
        self.nim.clear()
        self.kelas.clear()
        self.jk.setCurrentIndex(0)

        self.adjustSize()

    def reset_form(self):

        self.nama.clear()
        self.nim.clear()
        self.kelas.clear()
        self.jk.setCurrentIndex(0)

        self.data_list.clear()
        self.hasil.setText("")

        self.resize(420, 300)


app = QApplication(sys.argv)
window = BiodataForm()
window.show()
sys.exit(app.exec())