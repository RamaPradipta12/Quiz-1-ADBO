# Kelas Induk
class Karyawan:
    def __init__(self, nama, gaji):
        self.nama = nama
        self.gaji = gaji

    def hitung_bonus(self):
        # Method ini akan dioverride oleh subclass
        return 0

# Kelas Turunan 1: Karyawan Tetap
class KaryawanTetap(Karyawan):
    def hitung_bonus(self):
        return self.gaji * 0.10

# Kelas Turunan 2: Karyawan Kontrak
class KaryawanKontrak(Karyawan):
    def hitung_bonus(self):
        return self.gaji * 0.05
    


# Membuat objek karyawan
budi = KaryawanTetap("Budi", 8000000)
sita = KaryawanKontrak("Sita", 6000000)

# Menghitung bonus masing-masing
bonus_budi = budi.hitung_bonus()
bonus_sita = sita.hitung_bonus()
pendapatan_budi = budi.hitung_bonus()+budi.gaji
pendapatan_sita = sita.hitung_bonus()+sita.gaji

# Menampilkan hasil
print("Bonus Karyawan:")
print(f"{budi.nama}: Rp{bonus_budi:,.0f}")
print(f"{sita.nama}: Rp{bonus_sita:,.0f}")

# Menghitung total bonus semua karyawan
total_bonus = bonus_budi + bonus_sita
print(f"\nTotal Bonus Seluruh Karyawan: Rp{total_bonus:,.0f}")


print(f"{budi.nama}: Rp{pendapatan_budi:,.0f}")
print(f"{sita.nama}: Rp{pendapatan_sita:,.0f}")# Quiz-1-ADBO
