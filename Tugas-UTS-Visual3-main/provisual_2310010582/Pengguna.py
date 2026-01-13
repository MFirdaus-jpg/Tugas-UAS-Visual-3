from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile, QDir, QDateTime
from PySide6.QtUiTools import QUiLoader
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QTextDocument
from crud import crud_pengguna


class Pengguna(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        filenya = QFile("formPengguna.ui")
        filenya.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.formPengguna = loader.load(filenya)
        self.formPengguna.setParent(self)
        self.resize(self.formPengguna.size())

        self.aksicrud = crud_pengguna()

        # ===== Tombol CRUD =====
        self.formPengguna.btnSimpan.clicked.connect(self.aksiSimpan)
        self.formPengguna.btnUbah.clicked.connect(self.aksiUbah)
        self.formPengguna.btnHapus.clicked.connect(self.aksiHapus)

        # ===== Tombol PRINT =====
        self.formPengguna.btnPrint.clicked.connect(self.aksiPrint)

        self.formPengguna.tabelPengguna.itemSelectionChanged.connect(
            self.isiFormOtomatis
        )

        self.tampilData()

    # =========================
    # TAMPIL DATA
    # =========================
    def tampilData(self):
        data = self.aksicrud.tampilPengguna()
        tabel = self.formPengguna.tabelPengguna
        tabel.setRowCount(0)

        for r, row in enumerate(data):
            tabel.insertRow(r)
            for c, val in enumerate(row):
                tabel.setItem(r, c, QTableWidgetItem(str(val)))

    # =========================
    # SIMPAN
    # =========================
    def aksiSimpan(self):
        id_pengguna = self.formPengguna.editId.text()
        nama = self.formPengguna.editNama.text()
        no_hp = self.formPengguna.editNoHP.text()
        nip = self.formPengguna.editNip.text()
        departement = self.formPengguna.editDepartement.text()
        jabatan = self.formPengguna.editJabatan.text()

        if QMessageBox.question(
            self, "Konfirmasi", "Simpan data pengguna?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:
            self.aksicrud.simpanPengguna(
                id_pengguna, nama, no_hp, nip, departement, jabatan
            )
            self.tampilData()
            self.kosongkanForm()

    # =========================
    # UBAH
    # =========================
    def aksiUbah(self):
        id_pengguna = self.formPengguna.editId.text()
        nama = self.formPengguna.editNama.text()
        no_hp = self.formPengguna.editNoHP.text()
        nip = self.formPengguna.editNip.text()
        departement = self.formPengguna.editDepartement.text()
        jabatan = self.formPengguna.editJabatan.text()

        if QMessageBox.question(
            self, "Konfirmasi", "Ubah data pengguna?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:
            self.aksicrud.ubahPengguna(
                id_pengguna, nama, no_hp, nip, departement, jabatan
            )
            self.tampilData()
            self.kosongkanForm()

    # =========================
    # HAPUS
    # =========================
    def aksiHapus(self):
        id_pengguna = self.formPengguna.editId.text()

        if QMessageBox.question(
            self, "Konfirmasi", "Hapus data pengguna?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:
            self.aksicrud.hapusPengguna(id_pengguna)
            self.tampilData()
            self.kosongkanForm()

    # =========================
    # ISI FORM OTOMATIS
    # =========================
    def isiFormOtomatis(self):
        baris = self.formPengguna.tabelPengguna.currentRow()
        if baris >= 0:
            tabel = self.formPengguna.tabelPengguna
            self.formPengguna.editId.setText(tabel.item(baris, 0).text())
            self.formPengguna.editNama.setText(tabel.item(baris, 1).text())
            self.formPengguna.editNoHP.setText(tabel.item(baris, 2).text())
            self.formPengguna.editNip.setText(tabel.item(baris, 3).text())
            self.formPengguna.editDepartement.setText(tabel.item(baris, 4).text())
            self.formPengguna.editJabatan.setText(tabel.item(baris, 5).text())

    # =========================
    # KOSONGKAN FORM
    # =========================
    def kosongkanForm(self):
        self.formPengguna.editId.clear()
        self.formPengguna.editNama.clear()
        self.formPengguna.editNoHP.clear()
        self.formPengguna.editNip.clear()
        self.formPengguna.editDepartement.clear()
        self.formPengguna.editJabatan.clear()

    # =========================
    # PRINT → AUTO SAVE PDF
    # =========================
    def aksiPrint(self):
        tabel = self.formPengguna.tabelPengguna
        row_count = tabel.rowCount()
        col_count = tabel.columnCount()

        if row_count == 0:
            QMessageBox.warning(self, "Peringatan", "Data masih kosong!")
            return

        # Folder project
        project_dir = QDir.currentPath()

        # Nama file otomatis
        waktu = QDateTime.currentDateTime().toString("yyyyMMdd_HHmmss")
        nama_file = f"Laporan_Pengguna_{waktu}.pdf"
        path_pdf = f"{project_dir}/{nama_file}"

        # Setup printer PDF
        printer = QPrinter(QPrinter.HighResolution)
        printer.setOutputFormat(QPrinter.PdfFormat)
        printer.setOutputFileName(path_pdf)

        # HTML
        html = """
        <h2 align="center">LAPORAN DATA PENGGUNA</h2>
        <table border="1" cellspacing="0" cellpadding="4" width="100%">
        <tr>
        """

        # Header tabel
        for col in range(col_count):
            header = tabel.horizontalHeaderItem(col).text()
            html += f"<th>{header}</th>"
        html += "</tr>"

        # Isi tabel
        for row in range(row_count):
            html += "<tr>"
            for col in range(col_count):
                item = tabel.item(row, col)
                isi = item.text() if item else ""
                html += f"<td>{isi}</td>"
            html += "</tr>"

        html += "</table>"

        # Cetak ke PDF (PySide6)
        dokumen = QTextDocument()
        dokumen.setHtml(html)
        dokumen.print_(printer)

        QMessageBox.information(
            self,
            "Berhasil",
            f"PDF berhasil disimpan di:\n{path_pdf}"
        )
