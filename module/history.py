import os
import pandas as pd
import module.account as account
import module.profile as profile

# keperluan akses csv
csvPesanTerkirim = "./data/KawanUPI_Interaction.csv"
csvProfile = "./data/KawanUPI_Profile.csv"
# keperluan input
OpsiHistory = 0

# buat bersihin layar
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# tampilan detail profil
def tampilan_detailProfil(Nama, Angkatan, Prodi, Kontak, Biodata):
    print(rf"""
  _  __                     _   _ ___ ___ 
 | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
 | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
 |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
       | || (_)__| |_ ___ _ _ _  _        
       | __ | (_-<  _/ _ \ '_| || |       
       |_||_|_/__/\__\___/_|  \_, |       
                              |__/                     
                                                

===========================================
Nama     : {Nama}
Angkatan : {Angkatan}
Prodi    : {Prodi}
Kontak   : {Kontak}

Biodata  :
{Biodata}
===========================================

""")

# tampilan opsi saat tampilan detail profil
def pilihan_detailProfil():
    print("""
Pilihan Opsi
(99) Kembali ke tampilan riwayat sebelumnya
""")

# tampilan header
def tampilan_header_riwayat(halaman_sekarang, total_halaman):
    print(rf"""
  _  __                     _   _ ___ ___ 
 | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
 | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
 |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
       | || (_)__| |_ ___ _ _ _  _        
       | __ | (_-<  _/ _ \ '_| || |       
       |_||_|_/__/\__\___/_|  \_, |       
                              |__/                     

Riwayat Pesan Terkirim ({account.currentUser}) - Halaman {halaman_sekarang}/{total_halaman}:
""")


def pilihan_riwayat():
    print("""Pilihan Opsi
(1) Lihat detail profil seseorang di riwayat
(2) Halaman sebelumnya
(3) Halaman berikutnya
(99) Kembali ke menu awal
""")

# cek input apakah valid atau tidak. (dipakai di tampilan history awal)
def CheckFailure_OpsiHistory():
    opsi_valid = (1, 2, 3, 99)
    input_valid = False
    pilihan = 0

    # Loop validasi terus berjalan selama input pengguna belum valid (bukan 1, 2, 3, atau 99)
    while not input_valid:
        input_opsiHistory = input("Masukkan Pilihan Anda: ").strip()

        if input_opsiHistory.isdigit():
            pilihan = int(input_opsiHistory)
            if pilihan in opsi_valid:
                input_valid = True
            else:
                print("Tidak ada opsi tersebut. Silakan pilih 1, 2, 3, atau 99.")
        else:
            print("Input tidak valid! Harap masukkan angka (1, 2, 3, atau 99).")

    return pilihan


# cek input apakah valid atau tidak. (dipakai setelah opsi melihat detail profil di menu history)
def CheckFailure_OpsiDetail():
    input_valid = False
    pilihan = 0

    # Loop validasi terus berjalan hingga user memasukkan angka 99 untuk kembali
    while not input_valid:
        input_opsiHistory = input("Masukkan Pilihan Anda: ").strip()

        if input_opsiHistory.isdigit():
            pilihan = int(input_opsiHistory)
            if pilihan == 99:
                input_valid = True
            else:
                print("Tidak ada opsi tersebut. Silakan pilih 99 untuk kembali.")
        else:
            print("Input tidak valid! Harap masukkan angka 99.")

    return pilihan

# fitur lihat detail profil
def LihatDetailProfil(daftar_penerima, df_Profile):
    jumlah_riwayat = len(daftar_penerima)
    urutan_valid = False
    indeks_tujuan = 0

    # input untuk memilih profil yang ingin dilihat lebih lanjut
    # Loop validasi terus berjalan hingga user memilih nomor profil penerima yang sesuai daftar riwayat
    while not urutan_valid:
        raw_urutan = input(f"Pilih nomor profil yang ingin dilihat (1 - {jumlah_riwayat}): ").strip()

        if raw_urutan.isdigit():
            nomor = int(raw_urutan)
            if 1 <= nomor <= jumlah_riwayat:
                indeks_tujuan = nomor - 1
                urutan_valid = True
            else:
                print(f"Nomor profil harus antara 1 sampai {jumlah_riwayat}!")
        else:
            print("Input tidak valid! Masukkan angka sesuai nomor profil.")

    id_tujuan = daftar_penerima[indeks_tujuan]
    akun_aktif = account.currentUser.strip()

    # Ambil nama kolom secara dinamis dari header CSV agar tidak memakai iloc
    kolom_profil = list(df_Profile.columns)
    kolom_id = kolom_profil[0]
    kolom_nama = kolom_profil[1]
    kolom_angkatan = kolom_profil[2]
    kolom_prodi = kolom_profil[3]
    kolom_biodata = kolom_profil[4]
    kolom_kontak = kolom_profil[5]

    data_profil = df_Profile[df_Profile[kolom_id].str.strip().str.lower() == id_tujuan.lower()]
    daftar_cocok = data_profil.to_dict(orient="records")

    if len(daftar_cocok) == 0:
        print(f"Data profil untuk ID '{id_tujuan}' tidak ditemukan di KawanUPI_Profile.csv.")
        input("Tekan Enter untuk kembali...")
    else:
        baris = daftar_cocok[0]
        Nama = baris[kolom_nama].strip() if baris[kolom_nama].strip() else id_tujuan
        Angkatan = baris[kolom_angkatan].strip() if baris[kolom_angkatan].strip() else "-"
        Prodi = baris[kolom_prodi].strip() if baris[kolom_prodi].strip() else "-"
        Biodata = baris[kolom_biodata].strip() if baris[kolom_biodata].strip() else "-"
        Kontak = baris[kolom_kontak].strip() if baris[kolom_kontak].strip() else "-"

        # Cek status relasi dua arah menggunakan fungsi dari module.profile
        if profile.cek_status_relasi(akun_aktif, id_tujuan):
            kontak_tampil = Kontak
        else:
            kontak_tampil = "[Tersembunyi - Saling kirim pesan untuk melihat kontak]"

        opsi_detail = 0

        # Loop tampilan detail profil terus berjalan hingga user memilih 99 untuk kembali ke riwayat
        while opsi_detail != 99:
            clear_screen()
            tampilan_detailProfil(Nama, Angkatan, Prodi, kontak_tampil, Biodata)
            pilihan_detailProfil()
            opsi_detail = CheckFailure_OpsiDetail()

# fitur history
def fitur_history():
    global OpsiHistory
    OpsiHistory = 0
    halaman = 1
    batas_per_halaman = 5

    # Loop utama riwayat pesan terus berjalan hingga user memilih opsi 99 (kembali ke menu awal)
    while OpsiHistory != 99:
        clear_screen()

        # dapetin akun saat ini dari module account.py
        akun_aktif = account.currentUser.strip()

        # Baca ulang data CSV terbaru agar pesan yang baru dikirim langsung muncul
        df_PesanTerkirim = pd.read_csv(csvPesanTerkirim, dtype=str).fillna("")
        df_PesanTerkirim.columns = df_PesanTerkirim.columns.str.strip()

        df_Profile = pd.read_csv(csvProfile, dtype=str).fillna("")
        df_Profile.columns = df_Profile.columns.str.strip()

        # Ambil nama kolom secara dinamis dari header CSV
        kolom_interaksi = list(df_PesanTerkirim.columns)
        kolom_penerima = kolom_interaksi[0]
        kolom_pengirim = kolom_interaksi[1]
        kolom_pesan = kolom_interaksi[2]

        kolom_profil = list(df_Profile.columns)
        kolom_id = kolom_profil[0]
        kolom_nama = kolom_profil[1]

        # Ambil baris riwayat dengan Pengirim == akun_aktif
        hasil_riwayat = df_PesanTerkirim[
            df_PesanTerkirim[kolom_pengirim].str.strip() == akun_aktif
        ][[kolom_penerima, kolom_pengirim, kolom_pesan]]

        semua_riwayat = hasil_riwayat.to_dict(orient="records")
        total_data = len(semua_riwayat)
        total_halaman = max(1, (total_data + batas_per_halaman - 1) // batas_per_halaman)

        if halaman > total_halaman:
            halaman = total_halaman
        if halaman < 1:
            halaman = 1

        # 1. tampilan Header
        tampilan_header_riwayat(halaman, total_halaman)

        # 2. tampilan Isi Riwayat Pesan (maksimal 5 pesan terkirim per halaman)
        daftar_penerima = []
        if total_data == 0:
            print("Belum ada riwayat pesan terkirim.\n")
        else:
            # Loop mengumpulkan seluruh ID penerima agar nomor profil konsisten di semua halaman
            for item in semua_riwayat:
                daftar_penerima.append(item[kolom_penerima].strip())

            # buat menentukan halaman awal dan akhir
            indeks_awal = (halaman - 1) * batas_per_halaman
            indeks_akhir = indeks_awal + batas_per_halaman
            riwayat_halaman = semua_riwayat[indeks_awal:indeks_akhir]

            # Loop menampilkan maksimal 5 pesan terkirim pada halaman aktif sesuai format gambar
            for offset, row in enumerate(riwayat_halaman):
                nomor_profil = indeks_awal + offset + 1
                id_penerima = row[kolom_penerima].strip()
                isi_pesan = row[kolom_pesan].strip()

                cocok_profil = df_Profile[df_Profile[kolom_id].str.strip().str.lower() == id_penerima.lower()]

                # Ubah tabel hasil filter jadi list dictionary biar gampang dibaca per baris
                daftar_cocok = cocok_profil.to_dict(orient="records")

                if len(daftar_cocok) > 0 and daftar_cocok[0][kolom_nama].strip():
                    nama_tampil = daftar_cocok[0][kolom_nama].strip()
                else:
                    nama_tampil = id_penerima

                print(f"==================== PROFIL {nomor_profil} ====================")
                print(f"Nama     : {nama_tampil}")
                print("Isi Pesan:")
                print(f'"{isi_pesan}"\n')

        # 3. Bagian Pilihan Opsi
        pilihan_riwayat()
        OpsiHistory = CheckFailure_OpsiHistory()

        if OpsiHistory == 1:
            if len(daftar_penerima) == 0:
                print("Riwayat masih kosong, tidak ada profil yang bisa dilihat.")
                input("Tekan Enter untuk melanjutkan...")
            else:
                LihatDetailProfil(daftar_penerima, df_Profile)
        elif OpsiHistory == 2:
            if halaman > 1:
                halaman -= 1
            else:
                print("Anda sudah berada di halaman pertama.")
                input("Tekan Enter untuk melanjutkan...")
        elif OpsiHistory == 3:
            if halaman < total_halaman:
                halaman += 1
            else:
                print("Anda sudah berada di halaman terakhir.")
                input("Tekan Enter untuk melanjutkan...")


# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    fitur_history()