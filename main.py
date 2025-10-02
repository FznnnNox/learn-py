# Mencetak nilai-nilai ke layar
nama = 'Ahmad Fauzan'
usia = 16
belum_menikah = False

print('nama:', nama)
print('usia:', usia)
print('sudah menikah:', belum_menikah)

# Menginput nama dan menggabungkannya
nama = str(input("Siapa nama kamu : "))
kota = str(input("Dikota mana kamu tinggal : "))
gabung = nama +' '+ kota
print(f"Nama kamu digabung menjadi : {gabung}")

# Menghasilkan angka acak
import random
print(random.randint(0,20))

# Menampilkan kalender masehi
import calendar

yy = int(input("Masukan Tahun: "))
mm = int(input("Masukan Bulan: "))

print(calendar.month(yy, mm))