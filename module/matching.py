import os
from datetime import datetime 
import pandas as pd
import module.account as account
import module.profile as profile

# Keperluan akses csv
csvProfil = "./data/KawanUPI_Profile.csv"
csvInteraksi = "./data/KawanUPI_Interaction.csv"

# variabel kosong buat tempat nyimpen 1 baris csv yang diambil lalu di pecah jadi variabel ini
User_ID = ""
Nama = ""
Angkatan = ""
Prodi = ""
Biodata = ""
Kontak = ""

status_opsi = 0
BisaKirimPesan = False

# buat bersihin layar
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# tampilan pencarian acak (match)
def tampilan_PencarianAcak(Nama, Angkatan, Prodi, Kontak_Tampil, Biodata):
    print(rf"""
    _  __                     _   _ ___ ___ 
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
            __  __      _      _                    
            |  \/  |__ _| |_ __| |_                  
            | |\/| / _` |  _/ _| ' \                 
            |_|  |_\__,_|\__\__|_||_|                
                                                    
====================================================
Nama        : {Nama}
Angkatan    : {Angkatan}
Prodi       : {Prodi}
Kontak      : {Kontak_Tampil}

Biodata:
{Biodata}
====================================================

    """)

# tampilian opsi pada penarian acak
def Pilihan_PencarianAcak():
    print("""
Pilihan Opsi
(1) Interaksi & kirim pesan
(2) Lewati
(99) Kembali ke menu awal    
    """)

# buat cek kesalahan input
def CheckFailure_OpsiMatch():
    input_valid = False
    pilihan = 0

    # Loop akan terus berjalan selama input pengguna belum valid (bukan 1, 2, atau 99)
    while not input_valid:
        raw_input = input("Masukkan Pilihan Anda: ").strip()

        if raw_input.isdigit():
            pilihan = int(raw_input)
            if pilihan in (1, 2, 99):
                input_valid = True
            else:
                print("Tidak ada opsi tersebut. Silakan pilih 1, 2, atau 99.")
        else:
            print("Input tidak valid! Harap masukkan angka (1, 2, atau 99).")

    return pilihan

# ini buat ubah status bisa kirim pesan berdasarkan input
def proses_OpsiMatch():
    global BisaKirimPesan, status_opsi
    pilihan = CheckFailure_OpsiMatch()
    if pilihan == 1:
        BisaKirimPesan = True
    elif pilihan == 2:
        BisaKirimPesan = False
    elif pilihan == 99:
        status_opsi = 99

# buat kirim pesan saat match
def KirimPesan_Match():
    global BisaKirimPesan
    if BisaKirimPesan:
        # Mengambil username akun yang sedang aktif dari module.account
        pengirim_aktif = account.currentUser.strip()

        message = input("Masukkan Pesan anda: \n")

        # [BARU] Mengambil tanggal & jam saat pesan dikirim
        waktu_sekarang = datetime.now().strftime("%d-%m-%Y %H:%M")

        # Cek apakah akhir file sudah memiliki baris baru (\n) tanpa menggunakan .seek()
        if os.path.exists(csvInteraksi) and os.path.getsize(csvInteraksi) > 0:
            with open(csvInteraksi, mode="r", encoding="utf-8") as f_cek:
                isi_file = f_cek.read()
                if len(isi_file) > 0 and isi_file[-1] != "\n":
                    with open(csvInteraksi, mode="a", encoding="utf-8") as f_enter:
                        f_enter.write("\n")

        # [BARU] Menambahkan kolom waktu_sekarang (urutan: Penerima, Pengirim, Pesan, Waktu)
        baris_baru = pd.DataFrame([[User_ID, pengirim_aktif, message, waktu_sekarang]])
        baris_baru.to_csv(csvInteraksi, mode="a", header=False, index=False, encoding="utf-8")

        print(f"Pesan berhasil dikirim ke {Nama} sebagai {pengirim_aktif}!")
        input("Tekan apa saja untuk melanjutkan...")
        BisaKirimPesan = False


# Fitur utama match
def fitur_match():
    global status_opsi, User_ID, Nama, Angkatan, Prodi, Biodata, Kontak
    status_opsi = 0

    df_Match = pd.read_csv(csvProfil, dtype=str).fillna("")
    df_Match.columns = df_Match.columns.str.strip()

    # Ambil nama kolom secara dinamis dari header CSV
    kolom_profil = list(df_Match.columns)
    kolom_id = kolom_profil[0]
    kolom_nama = kolom_profil[1]
    kolom_angkatan = kolom_profil[2]
    kolom_prodi = kolom_profil[3]
    kolom_biodata = kolom_profil[4]
    kolom_kontak = kolom_kontak = kolom_profil[5]

    # dapetin akun saat ini dari module account.py
    akun_aktif = account.currentUser.strip()
    kandidat_match = df_Match[df_Match[kolom_id].str.strip().str.lower() != akun_aktif.lower()]

    # pengaman jika csvnya menghilang
    if kandidat_match.empty:
        kandidat_match = df_Match

    # Loop pencarian profil acak terus berjalan hingga pengguna memilih opsi 99 (kembali ke menu awal)
    while status_opsi != 99:
        clear_screen()

        # Ambil 1 baris acak sebagai dictionary
        baris = kandidat_match.sample(n=1).to_dict(orient="records")[0]
        User_ID = baris[kolom_id].strip()
        Nama = baris[kolom_nama].strip()
        Angkatan = baris[kolom_angkatan].strip()
        Prodi = baris[kolom_prodi].strip()
        Biodata = baris[kolom_biodata].strip()
        Kontak = baris[kolom_kontak].strip()

        # Cek status relasi dua arah dari module.profile
        if profile.cek_status_relasi(akun_aktif, User_ID):
            kontak_tampil = Kontak
        else:
            kontak_tampil = "[Tersembunyi - Saling kirim pesan untuk melihat kontak]"

        tampilan_PencarianAcak(Nama, Angkatan, Prodi, kontak_tampil, Biodata)
        Pilihan_PencarianAcak()
        proses_OpsiMatch()
        KirimPesan_Match()


# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    fitur_match()