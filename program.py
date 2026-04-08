import mysql.connector
import math

# =========================================
# KONEKSI DATABASE
# =========================================
def koneksi_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="db_angka"
    )


# =========================================
# TAMPILKAN DATA
# =========================================
def tampilkan_data(cursor):
    cursor.execute("SELECT * FROM angka")
    data = cursor.fetchall()
    """_summary_
    """
    print("\nDATA ANGKA:")
    print("+----+----------+")
    print("| id | angka    |")
    print("+----+----------+")

    for row in data:
        print(f"| {row[0]:<2} | {row[1]:<8} |")

    print("+----+----------+")


# =========================================
# UPDATE TEKS → ANGKA
# =========================================
def update_data(conn, cursor):
    mapping = {
        "satu": 1, "dua": 2, "tiga": 3, "empat": 4,
        "lima": 5, "enam": 6, "tujuh": 7,
        "delapan": 8, "sembilan": 9, "sepuluh": 10
    }

    for teks, angka in mapping.items():
        cursor.execute(
            "UPDATE angka SET angka=%s WHERE angka=%s",
            (angka, teks)
        )

    conn.commit()
    print("✔ Data berhasil diupdate menjadi angka")


# =========================================
# SORTING + GANJIL GENAP
# =========================================
def cek_ganjil_genap(cursor):
    cursor.execute("SELECT * FROM angka ORDER BY angka ASC")
    data = cursor.fetchall()

    print("\nHASIL CEK GANJIL/GENAP:")
    for row in data:
        angka = int(row[1])

        if angka % 2 == 0:
            print(f"{angka} = Genap")
        else:
            print(f"{angka} = Ganjil")


# =========================================
# HAPUS DATA GANJIL
# =========================================
def hapus_ganjil(conn, cursor):
    cursor.execute("DELETE FROM angka WHERE angka % 2 != 0")
    conn.commit()
    print("✔ Data ganjil berhasil dihapus")


# =========================================
# OOP - BANGUN DATAR
# =========================================
class BangunDatar:
    """Class induk"""

    def luas(self):
        pass

    def keliling(self):
        pass


class Persegi(BangunDatar):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2

    def keliling(self):
        return 4 * self.sisi


class Lingkaran(BangunDatar):
    def __init__(self, r):
        self.r = r

    def luas(self):
        return math.pi * self.r ** 2

    def keliling(self):
        return 2 * math.pi * self.r


class Segitiga(BangunDatar):
    def __init__(self, alas, tinggi):
        self.alas = alas
        self.tinggi = tinggi

    def luas(self):
        return 0.5 * self.alas * self.tinggi

    def keliling(self):
        return self.alas + self.tinggi + self.tinggi


# =========================================
# MENU BANGUN DATAR
# =========================================
def menu_bangun_datar():
    print("\n=== BANGUN DATAR ===")
    print("1. Persegi")
    print("2. Lingkaran")
    print("3. Segitiga")

    pilih = input("Pilih: ")

    if pilih == "1":
        s = int(input("Sisi: "))
        obj = Persegi(s)

    elif pilih == "2":
        r = int(input("Jari-jari: "))
        obj = Lingkaran(r)

    elif pilih == "3":
        a = int(input("Alas: "))
        t = int(input("Tinggi: "))
        obj = Segitiga(a, t)

    else:
        print("Pilihan salah!")
        return

    print("Luas:", obj.luas())
    print("Keliling:", obj.keliling())


# =========================================
# MAIN PROGRAM
# =========================================
def main():
    conn = koneksi_db()
    cursor = conn.cursor()

    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Tampilkan Data")
        print("2. Update ke Angka")
        print("3. Cek Ganjil/Genap")
        print("4. Hapus Ganjil")
        print("5. Bangun Datar")
        print("0. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tampilkan_data(cursor)

        elif pilih == "2":
            update_data(conn, cursor)

        elif pilih == "3":
            cek_ganjil_genap(cursor)

        elif pilih == "4":
            hapus_ganjil(conn, cursor)

        elif pilih == "5":
            menu_bangun_datar()

        elif pilih == "0":
            print("Program selesai")
            break

        else:
            print("Pilihan tidak valid!")


# =========================================
# RUN PROGRAM
# =========================================
if __name__ == "__main__":
    main()a