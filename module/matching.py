import os
import pandas as pd
import module.account as account
currentUser = account.currentUser

# Keperluan akses csv
csvProfil = "./data/KawanUPI_Profile.csv"
csvInteraksi = "./data/KawanUPI_Interaction.csv"

df_Match = pd.read_csv(csvProfil, dtype=str)
df_Match_Length = len(df_Match)

BiodataDitampilkan = df_Match.sample(n=1).iloc[0]
User_ID, Nama, Angkatan, Prodi, Biodata, Kontak = BiodataDitampilkan

status_opsi = 0
BisaKirimPesan = False


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def tampilan_PencarianAcak(Nama, Angkatan, Prodi, Kontak, Biodata):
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
Kontak      : {Kontak}

Biodata:
{Biodata}
====================================================

    """)


def Pilihan_PencarianAcak():
    print("""
Pilihan Opsi
(1) Interaksi & kirim pesan
(2) Lewati
(99) Kembali ke menu awal    
    """)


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


def proses_OpsiMatch():
    global BisaKirimPesan, status_opsi
    pilihan = CheckFailure_OpsiMatch()
    if pilihan == 1:
        BisaKirimPesan = True
    elif pilihan == 2:
        BisaKirimPesan = False
    elif pilihan == 99:
        status_opsi = 99


def KirimPesan_Match():
    global BisaKirimPesan
    if BisaKirimPesan:
        # Mengambil username akun yang sedang aktif dari module.account
        

        message = input("Masukkan Pesan anda: \n")

        # Cek apakah akhir file sudah memiliki baris baru (\n) tanpa menggunakan .seek()
        if os.path.exists(csvInteraksi) and os.path.getsize(csvInteraksi) > 0:
            with open(csvInteraksi, mode="r", encoding="utf-8") as f_cek:
                isi_file = f_cek.read()
                if len(isi_file) > 0 and isi_file[-1] != "\n":
                    with open(csvInteraksi, mode="a", encoding="utf-8") as f_enter:
                        f_enter.write("\n")

        # Menambahkan baris baru ke KawanUPI_Interaction.csv menggunakan pandas (kolom: Penerima, Pengirim, Pesan)
        baris_baru = pd.DataFrame([[User_ID, currentUser, message]])
        baris_baru.to_csv(csvInteraksi, mode="a", header=False, index=False, encoding="utf-8")

        print(f"Pesan berhasil dikirim ke {Nama} sebagai {currentUser}!")
        input("Tekan apa saja untuk melanjutkan...")
        BisaKirimPesan = False


# Fitur utama
def fitur_match():
    global status_opsi, User_ID, Nama, Angkatan, Prodi, Biodata, Kontak
    status_opsi = 0

    # Loop pencarian profil acak terus berjalan hingga pengguna memilih opsi 99 (kembali ke menu awal)
    while status_opsi != 99:
        clear_screen()
        User_ID, Nama, Angkatan, Prodi, Biodata, Kontak = df_Match.sample(n=1).iloc[0]

        tampilan_PencarianAcak(Nama, Angkatan, Prodi, Kontak, Biodata)
        Pilihan_PencarianAcak()
        proses_OpsiMatch()
        KirimPesan_Match()


# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    fitur_match()