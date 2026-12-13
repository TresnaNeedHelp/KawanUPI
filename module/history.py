import os
import pandas as pd
import module.account as account
import module.profile as profile

# keperluan akses csv
csvPesanTerkirim = "./data/KawanUPI_Interaction.csv"
csvProfile = "./data/KawanUPI_Profile.csv"

OpsiHistory = 0


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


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
                                                
{Nama}
============================================
Angkatan: {Angkatan}
Prodi: {Prodi}
Kontak: {Kontak}

Biodata:
{Biodata}

""")


def pilihan_detailProfil():
    print("""
Pilihan Opsi
(99) Kembali ke tampilan riwayat sebelumnya
""")


def tampilan_header_riwayat():
    print(rf"""
  _  __                     _   _ ___ ___ 
 | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
 | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
 |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
       | || (_)__| |_ ___ _ _ _  _        
       | __ | (_-<  _/ _ \ '_| || |       
       |_||_|_/__/\__\___/_|  \_, |       
                              |__/                     

Riwayat Pesan Terkirim:
""")


def pilihan_riwayat():
    print("""
Pilihan Opsi
(1) Lihat detail profil seseorang di riwayat
(99) Kembali ke menu awal
""")


def CheckFailure_OpsiHistory():
    input_valid = False
    pilihan = 0

    # Loop validasi terus berjalan selama input pengguna belum valid (bukan 1 atau 99)
    while not input_valid:
        input_opsiHistory = input("Masukkan Pilihan Anda: ").strip()

        if input_opsiHistory.isdigit():
            pilihan = int(input_opsiHistory)
            if pilihan in (1, 99):
                input_valid = True
            else:
                print("Tidak ada opsi tersebut. Silakan pilih 1 atau 99.")
        else:
            print("Input tidak valid! Harap masukkan angka (1 atau 99).")

    return pilihan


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


def LihatDetailProfil(daftar_penerima, df_Profile):
    jumlah_riwayat = len(daftar_penerima)
    urutan_valid = False
    indeks_tujuan = 0

    # Loop validasi terus berjalan hingga user memilih nomor urut penerima yang sesuai daftar riwayat
    while not urutan_valid:
        raw_urutan = input(f"Pilih nomor urut profil yang ingin dilihat (1 - {jumlah_riwayat}): ").strip()

        if raw_urutan.isdigit():
            nomor = int(raw_urutan)
            if 1 <= nomor <= jumlah_riwayat:
                indeks_tujuan = nomor - 1
                urutan_valid = True
            else:
                print(f"Nomor urut harus antara 1 sampai {jumlah_riwayat}!")
        else:
            print("Input tidak valid! Masukkan angka sesuai nomor urut.")

    id_tujuan = daftar_penerima[indeks_tujuan]
    akun_aktif = account.currentUser.strip()

    # Mengambil 1 baris biodata dari df_Profile sesuai User_ID penerima yang dipilih
    data_profil = df_Profile[df_Profile.iloc[:, 0].str.strip() == id_tujuan]

    if data_profil.empty:
        print(f"Data profil untuk ID '{id_tujuan}' tidak ditemukan di KawanUPI_Profile.csv.")
        input("Tekan Enter untuk kembali...")
    else:
        baris = data_profil.iloc[0]
        Nama = str(baris.iloc[1]).strip()
        Angkatan = str(baris.iloc[2]).strip()
        Prodi = str(baris.iloc[3]).strip()
        Biodata = str(baris.iloc[4]).strip()
        Kontak = str(baris.iloc[5]).strip()

        # Cek status relasi dua arah menggunakan fungsi dari module.profile
        if profile.cek_status_relasi(akun_aktif, id_tujuan):
            kontak_tampil = Kontak
        else:
            kontak_tampil = "[Tersembunyi - Saling kirim pesan terlebih dahulu untuk membuka kontak]"

        opsi_detail = 0

        # Loop tampilan detail profil terus berjalan hingga user memilih 99 untuk kembali ke riwayat
        while opsi_detail != 99:
            clear_screen()
            tampilan_detailProfil(Nama, Angkatan, Prodi, kontak_tampil, Biodata)
            pilihan_detailProfil()
            opsi_detail = CheckFailure_OpsiDetail()


def fitur_history():
    global OpsiHistory
    OpsiHistory = 0

    # Loop utama riwayat pesan terus berjalan hingga user memilih opsi 99 (kembali ke menu awal)
    while OpsiHistory != 99:
        clear_screen()

        akun_aktif = account.currentUser.strip()

        # Baca ulang data CSV terbaru agar pesan yang baru dikirim langsung muncul
        df_PesanTerkirim = pd.read_csv(csvPesanTerkirim, dtype=str).fillna("")
        df_PesanTerkirim.columns = df_PesanTerkirim.columns.str.strip()

        df_Profile = pd.read_csv(csvProfile, dtype=str).fillna("")
        df_Profile.columns = df_Profile.columns.str.strip()

        # Ambil baris riwayat dengan Pengirim == akun_aktif
        hasil_riwayat = df_PesanTerkirim[
            df_PesanTerkirim["Pengirim"].str.strip() == akun_aktif
        ][["Penerima", "Pengirim", "Pesan"]]

        # 1. Bagian Header
        tampilan_header_riwayat()

        # 2. Bagian Isi Riwayat Pesan
        daftar_penerima = []
        if hasil_riwayat.empty:
            print("Belum ada riwayat pesan terkirim.\n")
        else:
            # Loop menampilkan setiap pesan terkirim beserta nomor urut dan nama penerimanya
            for nomor, (_, row) in enumerate(hasil_riwayat.iterrows(), start=1):
                id_penerima = row["Penerima"].strip()
                daftar_penerima.append(id_penerima)

                # Cari nama penerima di df_Profile berdasarkan kolom pertama (User_ID)
                cocok_profil = df_Profile[df_Profile.iloc[:, 0].str.strip() == id_penerima]
                nama_tampil = cocok_profil.iloc[0, 1].strip() if not cocok_profil.empty else id_penerima

                print(f"{nomor}. [{nama_tampil}]\nPesan anda:\n\"{row['Pesan']}\"\n")

        # 3. Bagian Pilihan Opsi
        pilihan_riwayat()
        OpsiHistory = CheckFailure_OpsiHistory()

        if OpsiHistory == 1:
            if len(daftar_penerima) == 0:
                print("Riwayat masih kosong, tidak ada profil yang bisa dilihat.")
                input("Tekan Enter untuk melanjutkan...")
            else:
                LihatDetailProfil(daftar_penerima, df_Profile)


# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    fitur_history()