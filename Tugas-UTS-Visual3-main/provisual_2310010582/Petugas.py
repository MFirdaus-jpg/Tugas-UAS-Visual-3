from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile, QDir, QDateTime
from PySide6.QtUiTools import QUiLoader
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QTextDocument
from crud import crud_petugas


class Petugas(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        file = QFile("formPetugas.ui")
        file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.formPetugas = loader.load(file)
        self.formPetugas.setParent(self)
        self.resize(self.formPetugas.size())

        self.aksi = crud_petugas()

        # ===== Tombol CRUD =====
        self.formPetugas.btnSimpan.clicked.connect(self.simpan)
        self.formPetugas.btnUbah.clicked.connect(self.ubah)
        self.formPetugas.btnHapus.clicked.connect(self.hapus)

        # ===== Tombol PRINT =====
        self.formPetugas.btnPrint.clicked.connect(self.aksiPrint)

        self.formPetugas.tabelPetugas.cellClicked.connect(self.isiForm)

        self.tampilData()

    # =========================
    # TAMPIL DATA
    # =========================
    def tampilData(self):
        data = self.aksi.tampilPetugas()
        tbl = self.formPetugas.tabelPetugas
        tbl.setRowCount(0)

        for r, row in enumerate(data):
            tbl.insertRow(r)
            for c, val in enumerate(row):
                tbl.setItem(r, c, QTableWidgetItem(str(val)))

    # =========================
    # ISI FORM OTOMATIS
    # =========================
    def isiForm(self, row, col):
        tbl = self.formPetugas.tabelPetugas
        self.formPetugas.editidpetugas.setText(tbl.item(row, 0).text())
        self.formPetugas.editnamapetugas.setText(tbl.item(row, 1).text())
        self.formPetugas.edittelp.setText(tbl.item(row, 2).text())

    # =========================
    # SIMPAN
    # =========================
    def simpan(self):
        idp = self.formPetugas.editidpetugas.text()
        nama = self.formPetugas.editnamapetugas.text()
        telp = self.formPetugas.edittelp.text()

        if QMessageBox.question(
            self, "Konfirmasi", "Simpan data ini?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:
            self.aksi.simpanPetugas(idp, nama, telp)
            self.tampilData()
            self.kosongkan()

    # =========================
    # UBAH
    # =========================
    def ubah(self):
        idp = self.formPetugas.editidpetugas.text()
        nama = self.formPetugas.editnamapetugas.text()
        telp = self.formPetugas.edittelp.text()

        if QMessageBox.question(
            self, "Konfirmasi", "Ubah data ini?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:
            self.aksi.ubahPetugas(idp, nama, telp)
            self.tampilData()
            self.kosongkan()

    # =========================
    # HAPUS
    # =========================
    def hapus(self):
        idp = self.formPetugas.editidpetugas.text()

        if QMessageBox.question(
            self, "Konfirmasi", "Hapus data ini?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:
            self.aksi.hapusPetugas(idp)
            self.tampilData()
            self.kosongkan()

    # =========================
    # KOSONGKAN FORM
    # =========================
    def kosongkan(self):
        self.formPetugas.editidpetugas.clear()
        self.formPetugas.editnamapetugas.clear()
        self.formPetugas.edittelp.clear()

    # =========================
    # PRINT → AUTO SAVE PDF
    # =========================
    def aksiPrint(self):
        tabel = self.formPetugas.tabelPetugas
        row_count = tabel.rowCount()
        col_count = tabel.columnCount()

        if row_count == 0:
            QMessageBox.warning(self, "Peringatan", "Data masih kosong!")
            return

        # Folder project
        project_dir = QDir.currentPath()

        # Nama file otomatis
        waktu = QDateTime.currentDateTime().toString("yyyyMMdd_HHmmss")
        nama_file = f"Laporan_Petugas_{waktu}.pdf"
        path_pdf = f"{project_dir}/{nama_file}"

        # Setup printer PDF
        printer = QPrinter(QPrinter.HighResolution)
        printer.setOutputFormat(QPrinter.PdfFormat)
        printer.setOutputFileName(path_pdf)

        # HTML
        html = """
        <h2 align="center">LAPORAN DATA PETUGAS</h2>
        <table border="1" cellspacing="0" cellpadding="4" width="100%">
        <tr>
        """

        # Header
        for col in range(col_count):
            header = tabel.horizontalHeaderItem(col).text()
            html += f"<th>{header}</th>"
        html += "</tr>"

        # Data
        for row in range(row_count):
            html += "<tr>"
            for col in range(col_count):
                item = tabel.item(row, col)
                isi = item.text() if item else ""
                html += f"<td>{isi}</td>"
            html += "</tr>"

        html += "</table>"

        # Print ke PDF
        dokumen = QTextDocument()
        dokumen.setHtml(html)
        dokumen.print_(printer)

        QMessageBox.information(
            self,
            "Berhasil",
            f"PDF berhasil disimpan di:\n{path_pdf}"
        )
