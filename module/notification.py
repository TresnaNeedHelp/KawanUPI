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
    opsi_valid = ("1", "2", "3", "4", "99")
    input_opsiNotification = ""

    # Loop berjalan selama input bukan 1, 2, 3, 4, atau 99
    while input_opsiNotification not in opsi_valid:
        input_opsiNotification = input("Masukkan Pilihan Anda: ").strip()

        if input_opsiNotification not in opsi_valid:
            print("Error: Input tidak valid! Silakan masukkan angka 1, 2, 3, 4, atau 99.")

    return int(input_opsiNotification)


# buat menangani input saat di tampilan detail profil
def CheckFailure_OpsiDetail():
    input_opsiDetail = ""

    # Loop berjalan hingga user memilih 99 untuk kembali ke daftar notifikasi
    while input_opsiDetail != "99":
        input_opsiDetail = input("Masukkan Pilihan Anda: ").strip()

        if input_opsiDetail != "99":
            print("Error: Input tidak valid! Masukkan angka 99 untuk kembali.")

    return int(input_opsiDetail)


def KirimPesan_Notif(daftar_pengirim):
    jumlah_notif = len(daftar_pengirim)
    urutan_valid = False
    indeks_tujuan = 0

    # Loop sampai user pilih nomor urut profil yang sesuai daftar notifikasi yang ada
    while not urutan_valid:
        raw_urutan = input(f"Pilih nomor profil tujuan (1 - {jumlah_notif}): ").strip()

        if raw_urutan.isdigit():
            nomor = int(raw_urutan)
            if 1 <= nomor <= jumlah_notif:
                indeks_tujuan = nomor - 1
                urutan_valid = True
            else:
                print(f"Error: Nomor profil harus antara 1 sampai {jumlah_notif}!")
        else:
            print("Error: Input tidak valid! Masukkan angka sesuai nomor profil.")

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


def tampilan_detailProfil(nomor_profil, nama, angkatan, prodi, kontak, biodata):
    print(rf"""
     _  __                     _   _ ___ ___     
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|    
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| |     
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|    
 _  _     _   _  __ _         _   _             
| \| |___| |_(_)/ _(_)__ __ _| |_(_)___ _ _  ___
| .` / _ \  _| |  _| / _/ _` |  _| / _ \ ' \(_-<
|_|\_\___/\__|_|_| |_\__\__,_|\__|_\___/_||_/__/

================ DETAIL PROFIL {nomor_profil} ==================
Nama     : {nama}
Angkatan : {angkatan}
Prodi    : {prodi}
Kontak   : {kontak}

Biodata  :
{biodata}
""")


def pilihan_detailProfil():
    print("""Pilihan Opsi
(99) Kembali ke daftar notifikasi
""")


def LihatDetailProfil_Notif(daftar_pengirim, df_profil):
    jumlah_notif = len(daftar_pengirim)
    urutan_valid = False
    indeks_tujuan = 0
    nomor_pilihan = 1

    # Loop validasi nomor urut profil yang ingin dilihat detailnya
    while not urutan_valid:
        raw_urutan = input(f"Pilih nomor profil untuk melihat detail (1 - {jumlah_notif}): ").strip()

        if raw_urutan.isdigit():
            nomor = int(raw_urutan)
            if 1 <= nomor <= jumlah_notif:
                nomor_pilihan = nomor
                indeks_tujuan = nomor - 1
                urutan_valid = True
            else:
                print(f"Error: Nomor profil harus antara 1 sampai {jumlah_notif}!")
        else:
            print("Error: Input tidak valid! Masukkan angka sesuai nomor profil.")

    id_pengirim = daftar_pengirim[indeks_tujuan]
    akun_aktif = account.currentUser.strip()

    kolom_profil = list(df_profil.columns)
    kolom_id = kolom_profil[0]
    kolom_nama = kolom_profil[1]
    kolom_angkatan = kolom_profil[2]
    kolom_prodi = kolom_profil[3]
    kolom_biodata = kolom_profil[4]
    kolom_kontak = kolom_profil[5]

    cocok_profil = df_profil[df_profil[kolom_id].str.strip().str.lower() == id_pengirim.lower()]
    daftar_cocok = cocok_profil.to_dict(orient="records")

    if len(daftar_cocok) == 0:
        print(f"Data profil untuk '{id_pengirim}' tidak ditemukan di KawanUPI_Profile.csv.")
        input("Tekan Enter untuk kembali...")
    else:
        baris = daftar_cocok[0]
        nama = baris[kolom_nama].strip() if baris[kolom_nama].strip() else id_pengirim
        angkatan = baris[kolom_angkatan].strip() if baris[kolom_angkatan].strip() else "-"
        prodi = baris[kolom_prodi].strip() if baris[kolom_prodi].strip() else "-"
        biodata = baris[kolom_biodata].strip() if baris[kolom_biodata].strip() else "-"
        kontak_asli = baris[kolom_kontak].strip() if baris[kolom_kontak].strip() else "-"

        # Cek status relasi dua arah menggunakan fungsi dari module.profile
        if profile.cek_status_relasi(akun_aktif, id_pengirim):
            kontak_tampil = kontak_asli
        else:
            kontak_tampil = "[Tersembunyi - Saling kirim pesan untuk melihat kontak]"

        opsi_detail = 0
        # Loop tampilan detail profil terus berjalan hingga user menekan 99
        while opsi_detail != 99:
            clear_screen()
            tampilan_detailProfil(nomor_pilihan, nama, angkatan, prodi, kontak_tampil, biodata)
            pilihan_detailProfil()
            opsi_detail = CheckFailure_OpsiDetail()


def tampilan_notification(halaman_sekarang, total_halaman):
    print(rf""" 
     _  __                     _   _ ___ ___     
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|    
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| |     
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|    
 _  _     _   _  __ _         _   _             
| \| |___| |_(_)/ _(_)__ __ _| |_(_)___ _ _  ___
| .` / _ \  _| |  _| / _/ _` |  _| / _ \ ' \(_-<
|_|\_\___/\__|_|_| |_\__\__,_|\__|_\___/_||_/__/

Notifikasi Anda ({account.currentUser}) - Halaman {halaman_sekarang}/{total_halaman}:
""")


def pilihan_notifikasi():
    print("""Pilihan Opsi
(1) Interaksi & kirim pesan kepada seseorang di Notifikasi
(2) Lihat detail profil pengirim
(3) Halaman sebelumnya
(4) Halaman berikutnya
(99) Kembali ke menu awal
""")


def fitur_notification():
    OpsiNotif = 0
    halaman = 1
    batas_per_halaman = 5

    # Loop utama menu notifikasi terus berjalan hingga user memilih 99 (kembali ke menu awal)
    while OpsiNotif != 99:
        clear_screen()

        # Baca data interaksi dan profil terbaru dari CSV lalu bersihkan spasi pada header kolom
        df_interaksi = pd.read_csv(csvInteraksi, dtype=str).fillna("")
        df_interaksi.columns = df_interaksi.columns.str.strip()

        df_profil = pd.read_csv(csvProfil, dtype=str).fillna("")
        df_profil.columns = df_profil.columns.str.strip()

        # Ambil nama kolom secara dinamis dari header CSV agar tidak kena KeyError
        kolom_interaksi = list(df_interaksi.columns)
        kolom_penerima = kolom_interaksi[0]
        kolom_pengirim = kolom_interaksi[1]
        kolom_pesan = kolom_interaksi[2]

        kolom_profil = list(df_profil.columns)
        kolom_id = kolom_profil[0]
        kolom_nama = kolom_profil[1]

        akun_aktif = account.currentUser.strip()
        hasil = df_interaksi[df_interaksi[kolom_penerima].str.strip() == akun_aktif][
            [kolom_penerima, kolom_pengirim, kolom_pesan]
        ]

        # Ubah hasil filter ke list of dict agar tidak memakai iloc
        semua_notif = hasil.to_dict(orient="records")
        total_data = len(semua_notif)
        total_halaman = max(1, (total_data + batas_per_halaman - 1) // batas_per_halaman)

        if halaman > total_halaman:
            halaman = total_halaman
        if halaman < 1:
            halaman = 1

        # 1. Bagian Header
        tampilan_notification(halaman, total_halaman)

        # 2. Bagian Daftar Notifikasi (maksimal 5 per halaman, format blok PROFIL dengan Nama & Pesan)
        daftar_pengirim = []
        if total_data == 0:
            print("Belum ada notifikasi.\n")
        else:
            # Loop mengumpulkan seluruh ID pengirim agar nomor urut konsisten di semua halaman
            for item in semua_notif:
                daftar_pengirim.append(item[kolom_pengirim].strip())

            indeks_awal = (halaman - 1) * batas_per_halaman
            indeks_akhir = indeks_awal + batas_per_halaman
            notif_halaman = semua_notif[indeks_awal:indeks_akhir]

            # Loop menampilkan maksimal 5 notifikasi berisi header PROFIL, Nama, dan Pesan dalam tanda kutip
            for offset, row in enumerate(notif_halaman):
                nomor_profil = indeks_awal + offset + 1
                pengirim = row[kolom_pengirim].strip()
                pesan_masuk = row[kolom_pesan].strip()

                cocok_profil = df_profil[df_profil[kolom_id].str.strip().str.lower() == pengirim.lower()]
                daftar_cocok = cocok_profil.to_dict(orient="records")

                if len(daftar_cocok) > 0 and daftar_cocok[0][kolom_nama].strip():
                    nama_pengirim = daftar_cocok[0][kolom_nama].strip()
                else:
                    nama_pengirim = pengirim

                print(f"==================== PROFIL {nomor_profil} ====================")
                print(f"Nama     : {nama_pengirim}")
                print(f"Isi Pesan:")
                print(f'"{pesan_masuk}"\n')

        # 3. Bagian Footer Menu
        pilihan_notifikasi()

        OpsiNotif = CheckFailure_OpsiNotif()

        if OpsiNotif == 1:
            if len(daftar_pengirim) == 0:
                print("Tidak ada pengirim yang dapat dibalas karena notifikasi kosong.")
                input("Tekan Enter untuk melanjutkan...")
            else:
                KirimPesan_Notif(daftar_pengirim)
        elif OpsiNotif == 2:
            if len(daftar_pengirim) == 0:
                print("Notifikasi masih kosong, tidak ada detail profil yang bisa dilihat.")
                input("Tekan Enter untuk melanjutkan...")
            else:
                LihatDetailProfil_Notif(daftar_pengirim, df_profil)
        elif OpsiNotif == 3:
            if halaman > 1:
                halaman -= 1
            else:
                print("Anda sudah berada di halaman pertama.")
                input("Tekan Enter untuk melanjutkan...")
        elif OpsiNotif == 4:
            if halaman < total_halaman:
                halaman += 1
            else:
                print("Anda sudah berada di halaman terakhir.")
                input("Tekan Enter untuk melanjutkan...")


# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    fitur_notification()