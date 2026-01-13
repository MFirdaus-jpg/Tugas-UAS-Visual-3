import mysql.connector

class crud_petugas:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="dbvisual3_2310010582"
        )
        self.cursor = self.conn.cursor()

    def simpanPetugas(self, id_petugas, nama_petugas, telp):
        sql = "INSERT INTO petugas (id_petugas, nama_petugas, telp) VALUES (%s, %s, %s)"
        val = (id_petugas, nama_petugas, telp)
        self.cursor.execute(sql, val)
        self.conn.commit()

    def ubahPetugas(self, id_petugas, nama_petugas, telp):
        sql = "UPDATE petugas SET nama_petugas=%s, telp=%s WHERE id_petugas=%s"
        val = (nama_petugas, telp, id_petugas)
        self.cursor.execute(sql, val)
        self.conn.commit()

    def hapusPetugas(self, id_petugas):
        sql = "DELETE FROM petugas WHERE id_petugas=%s"
        val = (id_petugas,)
        self.cursor.execute(sql, val)
        self.conn.commit()

    def tampilPetugas(self):
        sql = "SELECT * FROM petugas"
        self.cursor.execute(sql)
        return self.cursor.fetchall()

class crud_pengguna:
    def __init__(self):
        import mysql.connector
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="dbvisual3_2310010582"
        )
        self.cursor = self.db.cursor()

    def tampilPengguna(self):
        self.cursor.execute("SELECT * FROM pengguna")
        return self.cursor.fetchall()

    def simpanPengguna(self, id_pengguna, nama, no_hp, nip, departement, jabatan):
        sql = "INSERT INTO pengguna (id_pengguna, nama, no_hp, nip, departement, jabatan) VALUES (%s, %s, %s, %s, %s, %s)"
        val = (id_pengguna, nama, no_hp, nip, departement, jabatan)
        self.cursor.execute(sql, val)
        self.db.commit()

    def ubahPengguna(self, id_pengguna, nama, no_hp, nip, departement, jabatan):
        sql = "UPDATE pengguna SET nama=%s, no_hp=%s, nip=%s, departement=%s, jabatan=%s WHERE id_pengguna=%s"
        val = (nama, no_hp, nip, departement, jabatan, id_pengguna)
        self.cursor.execute(sql, val)
        self.db.commit()

    def hapusPengguna(self, id_pengguna):
        sql = "DELETE FROM pengguna WHERE id_pengguna=%s"
        self.cursor.execute(sql, (id_pengguna,))
        self.db.commit()

class crud_pengaduan:
            def __init__(self):
                import mysql.connector
                self.db = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="",
                    database="dbvisual3_2310010582"
                )
                self.cursor = self.db.cursor()

            def tampilPengaduan(self):
                self.cursor.execute("""
                    SELECT p.id_pengaduan, u.nama, p.tgl_pengaduan, p.jobsite,
                           p.nama_alat, p.isi_laporan, p.kode_pengaduan
                    FROM pengaduan p
                    JOIN pengguna u ON p.id_pengguna = u.id_pengguna
                """)
                return self.cursor.fetchall()

            def tampilPengguna(self):
                self.cursor.execute("SELECT id_pengguna, nama FROM pengguna")
                return self.cursor.fetchall()

            def simpanPengaduan(self, id_pengaduan, id_pengguna, tgl_pengaduan, jobsite, nama_alat, isi_laporan, kode_pengaduan):
                sql = """INSERT INTO pengaduan
                         (id_pengaduan, id_pengguna, tgl_pengaduan, jobsite, nama_alat, isi_laporan, kode_pengaduan)
                         VALUES (%s, %s, %s, %s, %s, %s, %s)"""
                val = (id_pengaduan, id_pengguna, tgl_pengaduan, jobsite, nama_alat, isi_laporan, kode_pengaduan)
                self.cursor.execute(sql, val)
                self.db.commit()

            def ubahPengaduan(self, id_pengaduan, id_pengguna, tgl_pengaduan, jobsite, nama_alat, isi_laporan, kode_pengaduan):
                sql = """UPDATE pengaduan
                         SET id_pengguna=%s, tgl_pengaduan=%s, jobsite=%s,
                             nama_alat=%s, isi_laporan=%s, kode_pengaduan=%s
                         WHERE id_pengaduan=%s"""
                val = (id_pengguna, tgl_pengaduan, jobsite, nama_alat, isi_laporan, kode_pengaduan, id_pengaduan)
                self.cursor.execute(sql, val)
                self.db.commit()

            def hapusPengaduan(self, id_pengaduan):
                sql = "DELETE FROM pengaduan WHERE id_pengaduan=%s"
                self.cursor.execute(sql, (id_pengaduan,))
                self.db.commit()

class crud_tanggapan:
                    def __init__(self):
                        self.koneksi = mysql.connector.connect(
                            host="localhost",
                            user="root",
                            password="",
                            database="dbvisual3_2310010582"
                        )
                        self.kursor = self.koneksi.cursor()

                    def tampilTanggapan(self):
                        self.kursor.execute("""
                            SELECT tanggapan.id_tanggapan, pengaduan.kode_pengaduan,
                                   tanggapan.tgl_tanggapan, tanggapan.tanggapan
                            FROM tanggapan
                            INNER JOIN pengaduan ON tanggapan.id_pengaduan = pengaduan.id_pengaduan
                        """)
                        return self.kursor.fetchall()

                    def simpanTanggapan(self, id_pengaduan, tgl_tanggapan, tanggapan):
                        sql = "INSERT INTO tanggapan (id_pengaduan, tgl_tanggapan, tanggapan) VALUES (%s, %s, %s)"
                        val = (id_pengaduan, tgl_tanggapan, tanggapan)
                        self.kursor.execute(sql, val)
                        self.koneksi.commit()

                    def ubahTanggapan(self, id_tanggapan, id_pengaduan, tgl_tanggapan, tanggapan):
                        sql = "UPDATE tanggapan SET id_pengaduan=%s, tgl_tanggapan=%s, tanggapan=%s WHERE id_tanggapan=%s"
                        val = (id_pengaduan, tgl_tanggapan, tanggapan, id_tanggapan)
                        self.kursor.execute(sql, val)
                        self.koneksi.commit()

                    def hapusTanggapan(self, id_tanggapan):
                        sql = "DELETE FROM tanggapan WHERE id_tanggapan=%s"
                        self.kursor.execute(sql, (id_tanggapan,))
                        self.koneksi.commit()

                    def getListPengaduan(self):
                        self.kursor.execute("SELECT id_pengaduan, kode_pengaduan FROM pengaduan")
                        return self.kursor.fetchall()
