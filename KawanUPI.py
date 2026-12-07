import os
import pandas as pd
import random
csvLogin = "KawanUPI_Account.csv"
csvProfil = "KawanUPI_Profile.csv"





#Keperluan program
OpsiAplikasi = -1 #dipakai untuk memilih opsi (1), (2), (3). setelah berubah, harus dijadikan -1 biar opsinya ga lanjut

#Keperluan Login
InputUser_ID = ""
InputPassword = ""

#Keperluan Daftar
CreateUser_ID = ""
CreatePassword = ""

CurrentUser_ID = "" #Dipakai biar program tau yang login akun siapa

#keperluan pencarian acak
acak = random.randint(1, len(csvProfil))

#keperluan pencarian spesifik
InputPencarian = "" # dipakai untuk pencarian spesifik

#keperluan edit profil
#pilih opsi dulu

UpdateAngkatan = ""
UpdateProdi = ""
UpdateBiodata = ""




#tampilan awal
print
("""
KawanUPI

Pilih Opsi
(1) Masuk
(2) Daftar
(3) Keluar dari Aplikasi
""")

#Masuk
print
("""
KawanUPI

Masukkan ID_Nama Anda : (input ID_Nama)
Masukkan Kata Sandi Anda : (input kata sandi disini, kalau bisa teksnya harus jadi "*****" saat diketik)
""")

#Daftar
print
("""
KawanUPI

Buat ID_Nama Anda : (input ID_Nama)
Buat Kata Sandi Anda : (input kata sandi disini, kalau bisa teksnya harus jadi "*****" saat diketik)
Konfirmasi Kata Sandi Anda : 
""")


#Masuk tapi salah ID_Nama atau password
print
("""
KawanUPI

ID_Nama atau Kata sandi yang anda masukkan salah
(1) Coba lagi
(2) Daftar
(3) Kembali ke menu awal
""")


#tampilan setelah login
print
("""
Selamat Datang di KawanUPI!

Pilih opsi
(1) Pencarian Acak
(2) Pencarian Spesifik
(3) Edit Profil
(4) Keluar dari Aplikasi
""")

#tampilan jika input selain dari 1,2,3,4
print
("""
Selamat Datang di KawanUPI!

Tidak ada opsi tersebut.
Pilih opsi
(1) Pencarian Acak
(2) Pencarian Spesifik
(3) Edit Profil
(4) Keluar dari Aplikasi
""")














#tampilan saat mencari acak
print
("""
Nama orang
--------------------------------
angkatan:
prodi:

biodata:






Pilih Opsi:
(1) Interaksi & kirim pesan
(2) Lewati
(3) Cari Spesifik
(4) Edit profil
(5) Keluar dari aplikasi
""")
























#tampilan saat mencari spesifik
print
("""
Ketik hal yang ingin anda cari pada biodata seseorang: (disini input buat pencarian)
""")

print
("""
Terdapat (total profil) profil dengan pencarian anda
(1) Tampilkan
(2) Keluar dari Pencarian Spesifik
""")