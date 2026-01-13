from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile, QDir, QDateTime
from PySide6.QtUiTools import QUiLoader
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QTextDocument
from crud import crud_pengaduan


class Pengaduan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        filenya = QFile("formPengaduan.ui")
        filenya.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.formPengaduan = loader.load(filenya)
        self.formPengaduan.setParent(self)
        self.resize(self.formPengaduan.size())

        self.aksicrud = crud_pengaduan()

        # ===== Load Data =====
        self.tampilPenggunaCombo()
        self.tampilData()

        # ===== Koneksi Tombol =====
        self.formPengaduan.btnSimpan.clicked.connect(self.aksiSimpan)
        self.formPengaduan.btnUbah.clicked.connect(self.aksiUbah)
        self.formPengaduan.btnHapus.clicked.connect(self.aksiHapus)
        self.formPengaduan.btnPrint.clicked.connect(self.aksiPrint)

        self.formPengaduan.tabelPengaduan.cellClicked.connect(self.isiForm)

    # =========================
    # COMBOBOX PENGGUNA
    # =========================
    def tampilPenggunaCombo(self):
        self.formPengaduan.comboPengguna.clear()
        data = self.aksicrud.tampilPengguna()
        for id_pengguna, nama in data:
            self.formPengaduan.comboPengguna.addItem(nama, id_pengguna)

    # =========================
    # TAMPIL DATA TABEL
    # =========================
    def tampilData(self):
        data = self.aksicrud.tampilPengaduan()
        tabel = self.formPengaduan.tabelPengaduan
        tabel.setRowCount(0)

        for r, row in enumerate(data):
            tabel.insertRow(r)
            for c, val in enumerate(row):
                tabel.setItem(r, c, QTableWidgetItem(str(val)))

    # =========================
    # ISI FORM OTOMATIS
    # =========================
    def isiForm(self, row, column):
        tabel = self.formPengaduan.tabelPengaduan

        self.formPengaduan.editIdPengaduan.setText(tabel.item(row, 0).text())

        nama_pengguna = tabel.item(row, 1).text()
        index = self.formPengaduan.comboPengguna.findText(nama_pengguna)
        if index >= 0:
            self.formPengaduan.comboPengguna.setCurrentIndex(index)

        self.formPengaduan.editTglPengaduan.setText(tabel.item(row, 2).text())
        self.formPengaduan.editJobsite.setText(tabel.item(row, 3).text())
        self.formPengaduan.editNamaAlat.setText(tabel.item(row, 4).text())
        self.formPengaduan.editIsiLaporan.setPlainText(tabel.item(row, 5).text())
        self.formPengaduan.editKodePengaduan.setText(tabel.item(row, 6).text())

    # =========================
    # SIMPAN
    # =========================
    def aksiSimpan(self):
        if QMessageBox.question(
            self, "Konfirmasi", "Simpan data pengaduan?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:

            self.aksicrud.simpanPengaduan(
                self.formPengaduan.editIdPengaduan.text(),
                self.formPengaduan.comboPengguna.currentData(),
                self.formPengaduan.editTglPengaduan.text(),
                self.formPengaduan.editJobsite.text(),
                self.formPengaduan.editNamaAlat.text(),
                self.formPengaduan.editIsiLaporan.text(),
                self.formPengaduan.editKodePengaduan.text()
            )

            self.tampilData()
            QMessageBox.information(self, "Berhasil", "Data berhasil disimpan!")

    # =========================
    # UBAH
    # =========================
    def aksiUbah(self):
        if QMessageBox.question(
            self, "Konfirmasi", "Ubah data pengaduan?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:

            self.aksicrud.ubahPengaduan(
                self.formPengaduan.editIdPengaduan.text(),
                self.formPengaduan.comboPengguna.currentData(),
                self.formPengaduan.editTglPengaduan.text(),
                self.formPengaduan.editJobsite.text(),
                self.formPengaduan.editNamaAlat.text(),
                self.formPengaduan.editIsiLaporan.text(),
                self.formPengaduan.editKodePengaduan.text()
            )

            self.tampilData()
            QMessageBox.information(self, "Berhasil", "Data berhasil diubah!")

    # =========================
    # HAPUS
    # =========================
    def aksiHapus(self):
        if QMessageBox.question(
            self, "Konfirmasi", "Hapus data pengaduan?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:

            self.aksicrud.hapusPengaduan(
                self.formPengaduan.editIdPengaduan.text()
            )

            self.tampilData()
            QMessageBox.information(self, "Berhasil", "Data berhasil dihapus!")

    # =========================
    # PRINT → AUTO SAVE PDF
    # =========================
    def aksiPrint(self):
        tabel = self.formPengaduan.tabelPengaduan
        row_count = tabel.rowCount()
        col_count = tabel.columnCount()

        if row_count == 0:
            QMessageBox.warning(self, "Peringatan", "Data pengaduan masih kosong!")
            return

        # Folder project
        project_dir = QDir.currentPath()
        waktu = QDateTime.currentDateTime().toString("yyyyMMdd_HHmmss")
        nama_file = f"Laporan_Pengaduan_{waktu}.pdf"
        path_pdf = f"{project_dir}/{nama_file}"

        printer = QPrinter(QPrinter.HighResolution)
        printer.setOutputFormat(QPrinter.PdfFormat)
        printer.setOutputFileName(path_pdf)

        html = """
        <h2 align="center">LAPORAN DATA PENGADUAN</h2>
        <table border="1" cellspacing="0" cellpadding="4" width="100%">
        <tr>
        """

        for col in range(col_count):
            header = tabel.horizontalHeaderItem(col).text()
            html += f"<th>{header}</th>"
        html += "</tr>"

        for row in range(row_count):
            html += "<tr>"
            for col in range(col_count):
                item = tabel.item(row, col)
                isi = item.text() if item else ""
                html += f"<td>{isi}</td>"
            html += "</tr>"

        html += "</table>"

        dokumen = QTextDocument()
        dokumen.setHtml(html)
        dokumen.print_(printer)

        QMessageBox.information(
            self,
            "Berhasil",
            f"PDF berhasil disimpan di:\n{path_pdf}"
        )
