import os
import pandas as pd
import module.account as account
import module.profile as profile

# keperluan akses csv
csvInteraksi = "./data/KawanUPI_Interaction.csv"
csvProfil = "./data/KawanUPI_Profile.csv"


# buat bersihin layar
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


# buat menangani input tidak sesuai saat tampilan notifikasi
def CheckFailure_OpsiNotif():
    input_opsiNotification = ""

    # Loop berjalan selama input bukan "1" dan bukan "99"
    while input_opsiNotification not in ("1", "99"):
        input_opsiNotification = input("Masukkan Pilihan Anda: ").strip()

        if input_opsiNotification not in ("1", "99"):
            print("Error: Input tidak valid! Silakan masukkan angka 1 atau 99.")

    return int(input_opsiNotification)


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
    baris_baru = pd.DataFrame([[penerima_tujuan, account.currentUser.strip(), message]])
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


Notifikasi Anda ({account.currentUser}):
""")


def pilihan_notifikasi():
    print("""
Pilihan Opsi
(1) Interaksi & kirim pesan kepada seseorang di Notifikasi
(99) Kembali ke menu awal
""")


def fitur_notification():
    OpsiNotif = 0

    # Loop utama menu notifikasi terus berjalan hingga user memilih 99 (kembali ke menu awal)
    while OpsiNotif != 99:
        clear_screen()

        # Baca data interaksi dan profil terbaru dari CSV lalu bersihkan spasi pada header kolom
        df_interaksi = pd.read_csv(csvInteraksi, dtype=str).fillna("")
        df_interaksi.columns = df_interaksi.columns.str.strip()

        df_profil = pd.read_csv(csvProfil, dtype=str).fillna("")
        df_profil.columns = df_profil.columns.str.strip()

        akun_aktif = account.currentUser.strip()
        hasil = df_interaksi[df_interaksi["Penerima"].str.strip() == akun_aktif][["Penerima", "Pengirim", "Pesan"]]

        # 1. Bagian Header
        tampilan_notification()

        # 2. Bagian Daftar Notifikasi dari CSV
        daftar_pengirim = []
        if hasil.empty:
            print("Belum ada notifikasi.\n")
        else:
            # Loop menampilkan setiap pesan beserta info profil & kontak pengirim
            for nomor, (_, row) in enumerate(hasil.iterrows(), start=1):
                pengirim = row["Pengirim"].strip()
                daftar_pengirim.append(pengirim)

                cocok_profil = df_profil[df_profil.iloc[:, 0].str.strip().str.lower() == pengirim.lower()]
                if not cocok_profil.empty:
                    baris_profil = cocok_profil.iloc[0]
                    nama_pengirim = str(baris_profil.iloc[1]).strip() if len(baris_profil) > 1 and str(baris_profil.iloc[1]).strip() else pengirim
                    kontak_asli = str(baris_profil.iloc[5]).strip() if len(baris_profil) > 5 and str(baris_profil.iloc[5]).strip() else "-"
                else:
                    nama_pengirim = pengirim
                    kontak_asli = "-"

                # Cek status relasi dua arah menggunakan fungsi dari module.profile
                if profile.cek_status_relasi(akun_aktif, pengirim):
                    kontak_tampil = kontak_asli
                else:
                    kontak_tampil = "[Tersembunyi - Balas pesan terlebih dahulu untuk membuka kontak]"

                print(f"{nomor}. {nama_pengirim} (@{pengirim})")
                print(f"   Kontak : {kontak_tampil}")
                print(f"   Pesan  :\n   \"{row['Pesan']}\"\n")

        # 3. Bagian Footer Menu
        pilihan_notifikasi()

        OpsiNotif = CheckFailure_OpsiNotif()

        if OpsiNotif == 1:
            if len(daftar_pengirim) == 0:
                print("Tidak ada pengirim yang dapat dibalas karena notifikasi kosong.")
                input("Tekan Enter untuk melanjutkan...")
            else:
                KirimPesan_Notif(daftar_pengirim)


# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    fitur_notification()