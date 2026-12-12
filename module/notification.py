import os
import pandas as pd

# keperluan akun
currentAccount = "tresna"

# keperluan akses csv
csvInteraksi = "../data/KawanUPI_Interaction.csv"


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def CheckFailure_OpsiNotif():
    input_valid = False
    pilihan = 0

    # Loop sampai user masukin angka 1 atau 99
    while not input_valid:
        raw_input = input("Masukkan Pilihan Anda: ").strip()

        if raw_input.isdigit():
            pilihan = int(raw_input)
            if pilihan in (1, 99):
                input_valid = True
            else:
                print("Error: Opsi tidak tersedia! Silakan pilih 1 atau 99.")
        else:
            print("Error: Input tidak valid! Harap masukkan angka (1 atau 99).")

    return pilihan


def KirimPesan_Notif(daftar_pengirim):
    jumlah_notif = len(daftar_pengirim)
    urutan_valid = False
    indeks_tujuan = 0

    # Loop sampai user pilih nomor urut akun yang sesuai daftar notifikasi yang ada
    while not urutan_valid:
        raw_urutan = input(f"Pilih nomor urut akun tujuan (1 - {jumlah_notif}): ").strip()

        if raw_urutan.isdigit():
            nomor = int(raw_urutan)
            if 1 <= nomor <= jumlah_notif:
                indeks_tujuan = nomor - 1
                urutan_valid = True
            else:
                print(f"Error: Nomor urut harus antara 1 sampai {jumlah_notif}!")
        else:
            print("Error: Input tidak valid! Masukkan angka sesuai nomor urut.")

    penerima_tujuan = daftar_pengirim[indeks_tujuan]
    message = input(f"Masukkan pesan untuk {penerima_tujuan}:\n")

    # Cek apakah akhir file sudah memiliki baris baru (\n)
    if os.path.exists(csvInteraksi) and os.path.getsize(csvInteraksi) > 0:
        with open(csvInteraksi, mode="r", encoding="utf-8") as f_cek:
            isi_file = f_cek.read()
            if len(isi_file) > 0 and isi_file[-1] != "\n":
                with open(csvInteraksi, mode="a", encoding="utf-8") as f_enter:
                    f_enter.write("\n")

    # Menambahkan baris baru ke KawanUPI_Interaction.csv menggunakan pandas (kolom: Penerima, Pengirim, Pesan)
    baris_baru = pd.DataFrame([[penerima_tujuan, currentAccount, message]])
    baris_baru.to_csv(csvInteraksi, mode="a", header=False, index=False, encoding="utf-8")

    print(f"Pesan berhasil dikirim ke {penerima_tujuan}!")
    input("Tekan Enter untuk melanjutkan...")


def tampilan_notification():
    print(rf""" 
     _  __                     _   _ ___ ___     
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|    
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| |     
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|    
 _  _     _   _  __ _         _   _             
| \| |___| |_(_)/ _(_)__ __ _| |_(_)___ _ _  ___
| .` / _ \  _| |  _| / _/ _` |  _| / _ \ ' \(_-<
|_|\_\___/\__|_|_| |_\__\__,_|\__|_\___/_||_/__/


Notifikasi Anda:
""")


def pilihan_notifikasi():
    print("""
Pilihan Opsi
(1) Interaksi & kirim pesan kepada seseorang di Notifikasi
(99) Kembali ke menu awal
""")


def notification():
    opsi_notif = 0

    # Loop utama menu notifikasi terus berjalan hingga user memilih 99 (kembali ke menu awal)
    while opsi_notif != 99:
        clear_screen()

        # Baca data interaksi terbaru dari CSV
        df_interaksi = pd.read_csv(csvInteraksi, dtype=str)
        hasil = df_interaksi[df_interaksi["Penerima"].str.strip() == currentAccount][["Penerima", "Pengirim", "Pesan"]]

        # 1. Bagian Header
        tampilan_notification()

        # 2. Bagian Daftar Notifikasi dari CSV
        daftar_pengirim = []
        if hasil.empty:
            print("Belum ada notifikasi.\n")
        else:
            # Loop menampilkan setiap pesan beserta nomor urutnya
            for nomor, (_, row) in enumerate(hasil.iterrows(), start=1):
                pengirim = row["Pengirim"].strip()
                daftar_pengirim.append(pengirim)
                print(f"{nomor}. [{pengirim}]\nPesan:\n\"{row['Pesan']}\"\n")

        # 3. Bagian Footer Menu
        pilihan_notifikasi()

        opsi_notif = CheckFailure_OpsiNotif()

        if opsi_notif == 1:
            if len(daftar_pengirim) == 0:
                print("Tidak ada pengirim yang dapat dibalas karena notifikasi kosong.")
                input("Tekan Enter untuk melanjutkan...")
            else:
                KirimPesan_Notif(daftar_pengirim)


# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    notification()