from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile, QDir, QDateTime
from PySide6.QtUiTools import QUiLoader
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QTextDocument
from crud import crud_tanggapan


class Tanggapan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        filenya = QFile("formTanggapan.ui")
        filenya.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.ui = loader.load(filenya)
        self.ui.setParent(self)
        self.resize(self.ui.size())

        self.aksicrud = crud_tanggapan()

        # ===== Load Awal =====
        self.loadComboPengaduan()
        self.tampilData()

        # ===== Koneksi Tombol =====
        self.ui.btnSimpan.clicked.connect(self.aksiSimpan)
        self.ui.btnUbah.clicked.connect(self.aksiUbah)
        self.ui.btnHapus.clicked.connect(self.aksiHapus)
        self.ui.btnPrint.clicked.connect(self.aksiPrint)

        self.ui.tabelTanggapan.cellClicked.connect(self.isiOtomatis)

    # =========================
    # LOAD COMBO PENGADUAN
    # =========================
    def loadComboPengaduan(self):
        self.ui.comboPengaduan.clear()
        data = self.aksicrud.getListPengaduan()
        for row in data:
            self.ui.comboPengaduan.addItem(row[1], row[0])

    # =========================
    # TAMPIL DATA
    # =========================
    def tampilData(self):
        data = self.aksicrud.tampilTanggapan()
        tabel = self.ui.tabelTanggapan
        tabel.setRowCount(0)

        for r, row_data in enumerate(data):
            tabel.insertRow(r)
            for c, value in enumerate(row_data):
                tabel.setItem(r, c, QTableWidgetItem(str(value)))

    # =========================
    # ISI OTOMATIS
    # =========================
    def isiOtomatis(self, row, col):
        tabel = self.ui.tabelTanggapan

        self.ui.editIdTanggapan.setText(tabel.item(row, 0).text())
        self.ui.comboPengaduan.setCurrentText(tabel.item(row, 1).text())
        self.ui.editTanggalTanggapan.setText(tabel.item(row, 2).text())
        self.ui.editIsiTanggapan.setPlainText(tabel.item(row, 3).text())

    # =========================
    # SIMPAN
    # =========================
    def aksiSimpan(self):
        if QMessageBox.question(
            self, "Konfirmasi", "Yakin ingin menyimpan data?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:

            self.aksicrud.simpanTanggapan(
                self.ui.comboPengaduan.currentData(),
                self.ui.editTanggalTanggapan.text(),
                self.ui.editIsiTanggapan.text()
            )

            self.tampilData()
            QMessageBox.information(self, "Berhasil", "Data berhasil disimpan!")

    # =========================
    # UBAH
    # =========================
    def aksiUbah(self):
        if QMessageBox.question(
            self, "Konfirmasi", "Yakin ingin mengubah data?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:

            self.aksicrud.ubahTanggapan(
                self.ui.editIdTanggapan.text(),
                self.ui.comboPengaduan.currentData(),
                self.ui.editTanggalTanggapan.text(),
                self.ui.editIsiTanggapan.text()
            )

            self.tampilData()
            QMessageBox.information(self, "Berhasil", "Data berhasil diubah!")

    # =========================
    # HAPUS
    # =========================
    def aksiHapus(self):
        if QMessageBox.question(
            self, "Konfirmasi", "Yakin ingin menghapus data?",
            QMessageBox.Yes | QMessageBox.No
        ) == QMessageBox.Yes:

            self.aksicrud.hapusTanggapan(
                self.ui.editIdTanggapan.text()
            )

            self.tampilData()
            QMessageBox.information(self, "Berhasil", "Data berhasil dihapus!")

    # =========================
    # PRINT → AUTO SAVE PDF
    # =========================
    def aksiPrint(self):
        tabel = self.ui.tabelTanggapan
        row_count = tabel.rowCount()
        col_count = tabel.columnCount()

        if row_count == 0:
            QMessageBox.warning(self, "Peringatan", "Data tanggapan masih kosong!")
            return

        # Lokasi project
        project_dir = QDir.currentPath()
        waktu = QDateTime.currentDateTime().toString("yyyyMMdd_HHmmss")
        nama_file = f"Laporan_Tanggapan_{waktu}.pdf"
        path_pdf = f"{project_dir}/{nama_file}"

        printer = QPrinter(QPrinter.HighResolution)
        printer.setOutputFormat(QPrinter.PdfFormat)
        printer.setOutputFileName(path_pdf)

        html = """
        <h2 align="center">LAPORAN DATA TANGGAPAN</h2>
        <table border="1" cellspacing="0" cellpadding="4" width="100%">
        <tr>
        """

        # Header
        for col in range(col_count):
            header = tabel.horizontalHeaderItem(col).text()
            html += f"<th>{header}</th>"
        html += "</tr>"

        # Isi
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
