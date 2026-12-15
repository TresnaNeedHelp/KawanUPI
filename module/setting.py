import os
import pandas as pd
import module.account as account

# Keperluan akses csv
csvLogin = "./data/KawanUPI_Account.csv"

OpsiSetting = 0


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


# Tampilan utama setting
def tampilan_setting():
    print(rf""" 
 _  __                     _   _ ___ ___ 
| |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
| ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
|_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
     ___      _   _   _                  
    / __| ___| |_| |_(_)_ _  __ _        
    \__ \/ -_)  _|  _| | ' \/ _` |       
    |___/\___|\__|\__|_|_||_\__, |       
                            |___/        

Pengaturan Akun ({account.currentUser})
============================================
""")


def pilihan_setting():
    print("""Pilihan Opsi
(1) Lihat detail akun sendiri (Username & Password)
(2) Log out (kembali ke menu awal)
(99) Kembali ke menu sebelumnya
""")


# Tampilan buat opsi (1) di setting
def tampilan_detailAkun(username, password):
    print(rf""" 
 _  __                     _   _ ___ ___ 
| |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
| ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
|_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
     ___      _   _   _                  
    / __| ___| |_| |_(_)_ _  __ _        
    \__ \/ -_)  _|  _| | ' \/ _` |       
    |___/\___|\__|\__|_|_||_\__, |       
                            |___/        

Detail Akun Anda
============================================
Username : {username}
Password : {password}
""")


def pilihan_detailAkun():
    print("""
Pilihan Opsi
(99) Kembali ke menu setting
""")


# Buat menangani input tidak sesuai saat tampilan setting
def CheckFailure_OpsiSetting():
    input_valid = False
    pilihan = 0

    # Loop validasi terus berjalan hingga user memasukkan angka 1, 2, atau 99
    while not input_valid:
        raw_input = input("Masukkan Pilihan Anda: ").strip()

        if raw_input.isdigit():
            pilihan = int(raw_input)
            if pilihan in (1, 2, 99):
                input_valid = True
            else:
                print("Error: Opsi tidak tersedia! Silakan pilih 1, 2, atau 99.")
        else:
            print("Error: Input tidak valid! Harap masukkan angka (1, 2, atau 99).")

    return pilihan


# Buat menangani input tidak sesuai saat tampilan detail akun
def CheckFailure_OpsiDetailAkun():
    input_valid = False
    pilihan = 0

    # Loop validasi terus berjalan hingga user memasukkan angka 99 untuk kembali
    while not input_valid:
        raw_input = input("Masukkan Pilihan Anda: ").strip()

        if raw_input.isdigit():
            pilihan = int(raw_input)
            if pilihan == 99:
                input_valid = True
            else:
                print("Error: Opsi tidak tersedia! Silakan pilih 99 untuk kembali.")
        else:
            print("Error: Input tidak valid! Harap masukkan angka 99.")

    return pilihan


# Fitur ngeliat detail akun
def LihatDetailAkun():
    # Baca file KawanUPI_Account.csv dan bersihkan spasi pada nama kolom
    df_Account = pd.read_csv(csvLogin, dtype=str)
    df_Account.columns = df_Account.columns.str.strip()

    # Ambil 1 baris akun sesuai account.currentUser berdasarkan kolom pertama (username)
    data_akun = df_Account[df_Account.iloc[:, 0].str.strip() == account.currentUser]

    if data_akun.empty:
        print(f"Data akun untuk '{account.currentUser}' tidak ditemukan di {csvLogin}.")
        input("Tekan Enter untuk kembali...")
    else:
        username = data_akun.iloc[0, 0].strip()
        password = data_akun.iloc[0, 1].strip()
        opsi_detail = 0

        # Loop tampilan detail akun terus berjalan hingga user memilih 99 untuk kembali ke setting
        while opsi_detail != 99:
            clear_screen()
            tampilan_detailAkun(username, password)
            pilihan_detailAkun()
            opsi_detail = CheckFailure_OpsiDetailAkun()


# Fitur utama setting
def fitur_setting():
    global OpsiSetting
    OpsiSetting = 0

    # Loop utama menu setting terus berjalan hingga user memilih 2 (Log out) atau 99 (Kembali)
    while OpsiSetting not in (2, 99):
        clear_screen()
        tampilan_setting()
        pilihan_setting()
        OpsiSetting = CheckFailure_OpsiSetting()

        # Ke tampilan detail akun
        if OpsiSetting == 1:
            LihatDetailAkun()

    if OpsiSetting == 2:
        account.currentUser = ""
        account.hapus_session()
        print("Berhasil log out...")
        input("Tekan Enter untuk kembali ke menu awal...")
        return "logout"

    return "back"


# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    fitur_setting()