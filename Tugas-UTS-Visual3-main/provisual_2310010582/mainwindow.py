import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from Petugas import Petugas
from Pengguna import Pengguna
from Pengaduan import Pengaduan
from Tanggapan import Tanggapan

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        filenya = QFile("form.ui")
        filenya.open(QFile.ReadOnly)

        muatfile = QUiLoader()
        self.formMenu = muatfile.load(filenya)
        self.setCentralWidget(self.formMenu)
        self.resize(self.formMenu.size())

        # Hubungkan menu ke form
        self.formMenu.actionPetugas.triggered.connect(self.bukaformPetugas)
        self.formMenu.actionPengguna.triggered.connect(self.bukaformPengguna)
        self.formMenu.actionPengaduan.triggered.connect(self.bukaformPengaduan)
        self.formMenu.actionTanggapan.triggered.connect(self.bukaformTanggapan)

    # --- Buka form Petugas ---
    def bukaformPetugas(self):
        self.tampil = Petugas()
        self.tampil.show()

    def bukaformPengguna(self):
        self.tampil = Pengguna()
        self.tampil.show()

    def bukaformPengaduan(self):
        self.tampil = Pengaduan()
        self.tampil.show()

    def bukaformTanggapan(self):
        self.tampil = Tanggapan()
        self.tampil.show()

# --- Jalankan Aplikasi ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
