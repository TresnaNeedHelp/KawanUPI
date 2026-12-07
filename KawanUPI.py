# import os
# import pandas as pd
# import random
# csvLogin = "KawanUPI_Account.csv"
# csvProfil = "KawanUPI_Profile.csv"
from module.account import register, login
# from module.matching import for_you
# from module.search import find
# from module.profile import my_profile
# from module.notification import notification

def main_menu(id_user):

    while True:

        print(r"""

            ___  ___  ___  _____ _   _  ___  ___ _____ _   _ _   _ 
            |  \/  | / _ \|_   _| \ | | |  \/  ||  ___| \ | | | | |
            | .  . |/ /_\ \ | | |  \| | | .  . || |__ |  \| | | | |
            | |\/| ||  _  | | | | . ` | | |\/| ||  __|| . ` | | | |
            | |  | || | | |_| |_| |\  | | |  | || |___| |\  | |_| |
            \_|  |_/\_| |_/\___/\_| \_/ \_|  |_/\____/\_| \_/\___/ 
                                                       
                                                       
        """)

        print("1. For You")
        print("2. Find")
        print("3. My Profile")
        print("4. Notification")
        print("5. Setting")

        pilihan = input("\nSelect a menu : ")

        # if pilihan == "1":

        #     for_you(id_user)

        # elif pilihan == "2":

        #     find(id_user)

        # elif pilihan == "3":

        #     my_profile(id_user)

        # elif pilihan == "4":

        #     notification(id_user)

        # elif pilihan == "5":

        #     print("\nSuccessfully logged out!")
        #     break

        # else:

        #     print("\nInvalid menu selection!")


while True:

    print(r"""
     _   __                          _   _______ _____ 
    | | / /                         | | | | ___ \_   _|
    | |/ /  __ ___      ____ _ _ __ | | | | |_/ / | |  
    |    \ / _` \ \ /\ / / _` | '_ \| | | |  __/  | |  
    | |\  \ (_| |\ V  V / (_| | | | | |_| | |    _| |_ 
    \_| \_/\__,_| \_/\_/ \__,_|_| |_|\___/\_|    \___/ 

                    FIND YOUR PARTNER                                          
                                                   
    """)
    print("1. Login")
    print("2. Register")
    print("3. Exit")

    select = input("\nSelect a menu : ")

    if select == "1":
        id_user = login()
        if id_user != None:
            main_menu(id_user)

    elif select == "2":
        register()

    elif select == "3":
        print(r"""

       _____ _   _   ___   _   _  _   ____   _______ _   _ 
      |_   _| | | | / _ \ | \ | || | / /\ \ / /  _  | | | |
        | | | |_| |/ /_\ \|  \| || |/ /  \ V /| | | | | | |
        | | |  _  ||  _  || . ` ||    \   \ / | | | | | | |
        | | | | | || | | || |\  || |\  \  | | \ \_/ / |_| |
        \_/ \_| |_/\_| |_/\_| \_/\_| \_/  \_/  \___/ \___/ 
                                                     
                                                     
        """)
        break


# #Keperluan program
# OpsiAplikasi = -1 #dipakai untuk memilih opsi (1), (2), (3). setelah berubah, harus dijadikan -1 biar opsinya ga lanjut

# #Keperluan Login
# InputUser_ID = ""
# InputPassword = ""

# #Keperluan Daftar
# CreateUser_ID = ""
# CreatePassword = ""

# CurrentUser_ID = "" #Dipakai biar program tau yang login akun siapa

# #keperluan pencarian acak
# acak_vRandom = random.randint(1, len(csvProfil)) #acak pakai nomor, tapi ga memungkinkan
# acak = csvProfil.sample() #pandas, ambil sampel acak

# #keperluan pencarian spesifik
# InputPencarian = "" # dipakai untuk pencarian spesifik

# #keperluan edit profil
# #pilih opsi dulu

# UpdateAngkatan = ""
# UpdateProdi = ""
# UpdateBiodata = ""




# #tampilan awal
# def tampilan_awal ():
#     print
#     ("""
#     KawanUPI

#     Pilih Opsi
#     (1) Masuk
#     (2) Daftar
#     (3) Keluar dari Aplikasi
#     """)

# OpsiAplikasi = input("Pilih salah satu : ")

# #Kondisi aplikasi, opsi aplikasi harus selalu -1 jika sudah dipakai
# if OpsiAplikasi == 1:
#     print()
#     OpsiAplikasi == -1

# elif OpsiAplikasi == 2:
#     print()
#     OpsiAplikasi == -1

# elif OpsiAplikasi == 3:
#     print()
#     OpsiAplikasi == -1

# else:
#     print("Tidak ada opsi tersebut")
#     OpsiAplikasi == -1



# #Opsi Masuk
# print
# ("""
# KawanUPI

# Masukkan ID_Nama Anda : (input ID_Nama)
# Masukkan Kata Sandi Anda : (input kata sandi disini, kalau bisa teksnya harus jadi "*****" saat diketik)
# """)

# #Opsi Daftar (setelah daftar, alihkan ke tampilan login)
# print
# ("""
# KawanUPI

# Buat ID_Nama Anda : (input ID_Nama)
# Buat Kata Sandi Anda : (input kata sandi disini, kalau bisa teksnya harus jadi "*****" saat diketik)
# Konfirmasi Kata Sandi Anda : 
# """)

# #untuk tambah ke .csv
# #butuh input 
# with open(csvLogin, "a") as file:
#     file.write(CreateUser_ID, CreatePassword)


# #Masuk tapi salah ID_Nama atau password
# print
# ("""
# KawanUPI

# ID_Nama atau Kata sandi yang anda masukkan salah
# (1) Coba lagi
# (2) Daftar
# (3) Kembali ke menu awal
# """)
# if OpsiAplikasi == 1:
#     print("suruh coba lagi")
#     OpsiAplikasi == -1

# elif OpsiAplikasi == 2:
#     print("alihkan ke pendaftaran")
#     OpsiAplikasi == -1

# elif OpsiAplikasi == 3:
#     print("balikin ke awal")
#     OpsiAplikasi == -1

# else:
#     print("Tidak ada opsi tersebut")
#     OpsiAplikasi == -1




# #tampilan setelah login
# print
# ("""
# Selamat Datang di KawanUPI!

# Pilih opsi
# (1) Pencarian Acak
# (2) Pencarian Spesifik
# (3) Lihat Profil Pribadi
# (4) Keluar dari Aplikasi
# """)

# if OpsiAplikasi == 1:
#     print("alihkan ke pencarian acak")
#     OpsiAplikasi == -1

# elif OpsiAplikasi == 2:
#     print("alihkan ke pencarian spesifik")
#     OpsiAplikasi == -1

# elif OpsiAplikasi == 3:
#     print("alihkan ke profil pribadi")
#     OpsiAplikasi == -1

# elif OpsiAplikasi == 4:
#     print("alihkan ke menu awal")
#     OpsiAplikasi == -1


# else:
#     print("Tidak ada opsi tersebut")
#     OpsiAplikasi == -1

# #tampilan jika input selain dari 1,2,3,4
# print
# ("""
# Selamat Datang di KawanUPI!

# Tidak ada opsi tersebut.
# Pilih opsi
# (1) Pencarian Acak
# (2) Pencarian Spesifik
# (3) Lihat Profil Pribadi
# (4) Keluar dari Aplikasi
# """)














# #tampilan saat mencari acak
# print
# ("""
# Nama orang
# --------------------------------
# angkatan:
# prodi:

# biodata:






# Pilih Opsi:
# (1) Interaksi & kirim pesan
# (2) Lewati
# (3) Cari Spesifik
# (4) Lihat Profil Pribadi
# (5) Keluar dari aplikasi
# """)


























# #tampilan saat mencari spesifik
# print
# ("""
# Ketik hal yang ingin anda cari pada biodata seseorang: (disini input buat pencarian)
# """)

# print
# ("""
# Terdapat (total profil) profil dengan pencarian anda
# (1) Tampilkan
# (2) Keluar dari Pencarian Spesifik
# """)






# #tampilan profil pribadi
# print
# ("""
# Nama orang
# --------------------------------
# angkatan:
# prodi:

# biodata:






# Pilih Opsi:
# (1) Edit Nama Display, Angkatan & Prodi
# (2) Edit Biodata
# (3) Kembali
# """)


# if OpsiAplikasi == 1:
#     print("Lakukan Edit nama display, angkatan, prodi secara bertahap")
#     OpsiAplikasi == -1

# elif OpsiAplikasi == 2:
#     print("Lakukan edit biodata")
#     OpsiAplikasi == -1

# elif OpsiAplikasi == 3:
#     print("lakukan keluar")
#     OpsiAplikasi == -1

# else:
#     print("Tidak ada opsi tersebut")
#     OpsiAplikasi == -1