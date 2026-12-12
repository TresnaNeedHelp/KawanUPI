import os
import csv
import random
import pandas as pd

# keperluan akses dari file utama
# current pengirim ini harus mendapatkan nama akun yang sedang login, sementara ini pakai admin dulu
currentPengirim = "admin"

# keperluan akses csv
csvProfil = "../data/KawanUPI_Profile.csv"
csvInteraksi = "../data/KawanUPI_Interaction.csv"

df_Match = pd.read_csv(csvProfil, dtype=str)
df_Match_Length = len(df_Match)

BiodataDitampilkan = df_Match.sample(n=1).iloc[0]

randomNumber = random.randint(0, df_Match_Length - 1)
User_ID, Nama, Angkatan, Prodi, Biodata, Kontak = BiodataDitampilkan

OpsiMenu = 3

# keperluan interaksi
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
                                                    
    {Nama}
    ============================================
    Angkatan: {Angkatan}
    Prodi: {Prodi}
    Kontak: {Kontak}

    Biodata:
    {Biodata}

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


def OpsiMatch():
    global BisaKirimPesan, OpsiMenu
    pilihan = CheckFailure_OpsiMatch()
    if pilihan == 1:
        BisaKirimPesan = True
    elif pilihan == 2:
        BisaKirimPesan = False
    elif pilihan == 99:
        OpsiMenu = 99


def KirimPesan():
    global BisaKirimPesan
    if BisaKirimPesan:
        message = input("Masukkan Pesan anda: \n")
        kode_baru = "P0001"

        # Cek apakah file interaksi ada dan tidak kosong sebelum dibaca
        if os.path.exists(csvInteraksi) and os.path.getsize(csvInteraksi) > 0:
            df_interaksi = pd.read_csv(csvInteraksi, dtype=str)
            if not df_interaksi.empty:
                kode_terakhir = str(df_interaksi.iloc[-1, 0]).strip()
                bagian_angka = kode_terakhir[1:]
                
                if kode_terakhir.startswith("P") and bagian_angka.isdigit():
                    panjang_digit = len(bagian_angka)
                    angka_baru = int(bagian_angka) + 1
                    kode_baru = f"P{angka_baru:0{panjang_digit}d}"

        # Cek apakah akhir file sudah memiliki baris baru (\n)
        perlu_newline = False
        if os.path.exists(csvInteraksi) and os.path.getsize(csvInteraksi) > 0:
            with open(csvInteraksi, "rb") as f_cek:
                f_cek.seek(-1, os.SEEK_END)
                if f_cek.read(1) != b"\n":
                    perlu_newline = True

        # Menambahkan baris baru ke KawanUPI_Interaction.csv
        # menggunakan encoding="utf-8" supaya emoji bisa dipakai
        # menggunakan newline="" biar setelah menambahkan pesan, posisi menambah pesan selanjutnya di baris baru
        with open(csvInteraksi, mode="a", newline="", encoding="utf-8") as file:
            if perlu_newline:
                file.write("\n")
            writer = csv.writer(file)
            writer.writerow([kode_baru, currentPengirim, User_ID, message])

        print(f"Pesan berhasil dikirim ke {Nama}!")
        input("Tekan apa saja untuk melanjutkan...")
        BisaKirimPesan = False


# fitur utama
def match():
    global OpsiMenu, randomNumber, User_ID, Nama, Angkatan, Prodi, Biodata, Kontak
    OpsiMenu = 0

    # Loop pencarian profil acak terus berjalan hingga pengguna memilih opsi 99 (kembali ke menu awal)
    while OpsiMenu != 99:
        clear_screen()
        User_ID, Nama, Angkatan, Prodi, Biodata, Kontak = df_Match.sample(n=1).iloc[0]
        
        tampilan_PencarianAcak(Nama, Angkatan, Prodi, Kontak, Biodata)
        Pilihan_PencarianAcak()
        OpsiMatch()
        KirimPesan()

# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    match()