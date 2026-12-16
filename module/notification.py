import os
from datetime import datetime 
import pandas as pd
import module.account as account
import module.profile as profile

# keperluan akses csv
csvInteraksi = "./data/KawanUPI_Interaction.csv"
csvProfil = "./data/KawanUPI_Profile.csv"


# buat bersihin layar
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


# buat menangani input tidak sesuai saat tampilan notifikasi (opsi dinamis mengikuti halaman aktif)
def CheckFailure_OpsiNotif(opsi_valid):
    daftar_opsi_teks = ", ".join(opsi_valid)
    input_opsiNotification = ""

    # Loop berjalan selama input tidak sesuai opsi yang tersedia pada halaman saat ini
    while input_opsiNotification not in opsi_valid:
        input_opsiNotification = input("Masukkan Pilihan Anda : ").strip()

        if input_opsiNotification not in opsi_valid:
            print(f"Error: Input tidak valid! Pilih {daftar_opsi_teks}.")

    return input_opsiNotification


# Validasi pemilihan nomor urut profil yang tampil pada halaman aktif saat ini (sama seperti find.py)
def CheckFailure_PilihanProfil(nomor_awal, nomor_akhir):
    pilihan = ""

    # Loop validasi terus berjalan hingga user memilih nomor urut profil yang tampil di halaman saat ini
    while not pilihan.isdigit() or int(pilihan) < nomor_awal or int(pilihan) > nomor_akhir:
        pilihan = input(
            f"Pilih nomor profil tujuan ({nomor_awal} - {nomor_akhir}): "
        ).strip()

        if not pilihan.isdigit():
            print("Error: Masukkan nomor berupa angka.")
        elif int(pilihan) < nomor_awal or int(pilihan) > nomor_akhir:
            print(f"Error: Pilih nomor {nomor_awal} sampai {nomor_akhir}.")

    # Mengembalikan indeks list (dikurangi 1 karena nomor tampilan dimulai dari 1)
    return int(pilihan) - 1


# buat menangani input saat di tampilan detail profil
def CheckFailure_OpsiDetail():
    input_opsiDetail = ""

    # Loop berjalan hingga user memilih 99 untuk kembali ke daftar notifikasi
    while input_opsiDetail != "99":
        input_opsiDetail = input("Masukkan Pilihan Anda : ").strip()

        if input_opsiDetail != "99":
            print("Error: Input tidak valid! Masukkan angka 99 untuk kembali.")

    return int(input_opsiDetail)


def KirimPesan_Notif(daftar_pengirim, nomor_awal, nomor_akhir):
    indeks_tujuan = CheckFailure_PilihanProfil(nomor_awal, nomor_akhir)
    penerima_tujuan = daftar_pengirim[indeks_tujuan]
    message = input(f"Masukkan pesan untuk {penerima_tujuan}:\n").strip()

    if not message:
        print("Pesan tidak boleh kosong!")
        input("Tekan Enter untuk melanjutkan...")
        return

    # [BARU] Mengambil tanggal & jam saat pesan balasan dikirim
    waktu_sekarang = datetime.now().strftime("%d-%m-%Y %H:%M")

    # Cek apakah akhir file sudah memiliki baris baru (\n)
    if os.path.exists(csvInteraksi) and os.path.getsize(csvInteraksi) > 0:
        with open(csvInteraksi, mode="r", encoding="utf-8") as f_cek:
            isi_file = f_cek.read()
            if len(isi_file) > 0 and isi_file[-1] != "\n":
                with open(csvInteraksi, mode="a", encoding="utf-8") as f_enter:
                    f_enter.write("\n")

    # [BARU] Menambahkan baris baru ke KawanUPI_Interaction.csv (kolom: Penerima, Pengirim, Pesan, Waktu)
    baris_baru = pd.DataFrame([[penerima_tujuan, account.currentUser.strip(), message, waktu_sekarang]])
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


def LihatDetailProfil_Notif(daftar_pengirim, df_profil, nomor_awal, nomor_akhir):
    indeks_tujuan = CheckFailure_PilihanProfil(nomor_awal, nomor_akhir)
    nomor_pilihan = indeks_tujuan + 1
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

================================================
""")


def pilihan_notifikasi(total_data, ada_halaman_sebelumnya, ada_halaman_berikutnya):
    # Menampilkan opsi aksi yang tersedia pada halaman notifikasi aktif (mengikuti pola find.py)
    print("\nPilihan Opsi")
    opsi_valid = []

    if total_data > 0:
        print("(1) Interaksi & kirim pesan kepada seseorang di Notifikasi")
        print("(2) Lihat detail profil pengirim")
        opsi_valid.extend(["1", "2"])

    # Opsi navigasi halaman berikutnya hanya muncul jika masih ada data di halaman selanjutnya
    if ada_halaman_berikutnya:
        print("(3) Lanjut (halaman berikutnya)")
        opsi_valid.append("3")

    # Opsi navigasi halaman sebelumnya hanya muncul jika bukan berada di halaman pertama
    if ada_halaman_sebelumnya:
        print("(4) Kembali (halaman sebelumnya)")
        opsi_valid.append("4")

    print("(99) Kembali ke menu awal\n")
    opsi_valid.append("99")

    return opsi_valid


def fitur_notification():
    OpsiNotif = ""
    indeks_awal = 0
    batas_per_halaman = 5

    # Loop utama menu notifikasi terus berjalan hingga user memilih 99 (kembali ke menu awal)
    while OpsiNotif != "99":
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
        # [BARU] Ambil kolom Waktu jika tersedia di CSV
        kolom_waktu = kolom_interaksi[3] if len(kolom_interaksi) > 3 else None

        kolom_profil = list(df_profil.columns)
        kolom_id = kolom_profil[0]
        kolom_nama = kolom_profil[1]

        akun_aktif = account.currentUser.strip()
        kolom_ambil = [kolom_penerima, kolom_pengirim, kolom_pesan]
        if kolom_waktu:
            kolom_ambil.append(kolom_waktu)

        hasil = df_interaksi[df_interaksi[kolom_penerima].str.strip() == akun_aktif][kolom_ambil]

        # Ubah hasil filter ke list
        semua_notif = hasil.to_dict(orient="records")
        total_data = len(semua_notif)

        # Jaga agar indeks_awal tetap valid jika jumlah data berubah
        if indeks_awal >= total_data:
            indeks_awal = 0

        # 1. Bagian Header
        tampilan_notification()

        # 2. Bagian Daftar Notifikasi (maksimal 5 per halaman, sama seperti TampilkanHasil di find.py)
        daftar_pengirim = []
        indeks_akhir = 0

        if total_data == 0:
            print(f"Notifikasi Anda ({akun_aktif}):")
            print("Belum ada notifikasi.\n")
        else:
            # Kumpulkan seluruh ID pengirim sesuai urutan lengkap
            for item in semua_notif:
                daftar_pengirim.append(item[kolom_pengirim].strip())

            # Menentukan batas akhir indeks potongan data untuk halaman saat ini
            indeks_akhir = min(indeks_awal + batas_per_halaman, total_data)
            potongan_notif = semua_notif[indeks_awal:indeks_akhir]

            print(f"============ NOTIFIKASI ({akun_aktif}) ============")
            print("Jumlah notifikasi ditemukan :", total_data)
            print(f"Menampilkan notifikasi      : {indeks_awal + 1} - {indeks_akhir} dari {total_data}\n")

            # Loop menampilkan maksimal 5 notifikasi pada halaman aktif
            for nomor, row in enumerate(potongan_notif, start=indeks_awal + 1):
                pengirim = row[kolom_pengirim].strip()
                pesan_masuk = row[kolom_pesan].strip()
                # [BARU] Ambil nilai waktu pesan masuk
                waktu_pesan = row[kolom_waktu].strip() if kolom_waktu and row[kolom_waktu].strip() else "-"

                cocok_profil = df_profil[df_profil[kolom_id].str.strip().str.lower() == pengirim.lower()]
                daftar_cocok = cocok_profil.to_dict(orient="records")

                if len(daftar_cocok) > 0 and daftar_cocok[0][kolom_nama].strip():
                    nama_pengirim = daftar_cocok[0][kolom_nama].strip()
                else:
                    nama_pengirim = pengirim

                print(f"==================== PROFIL {nomor} ====================")
                print(f"Nama     : {nama_pengirim}")
                print(f"Waktu    : {waktu_pesan}")  # [BARU] Tampilkan tanggal & jam
                print(f"Isi Pesan:")
                print(f'"{pesan_masuk}"\n')

        # 3. Bagian Footer Menu dengan navigasi halaman dinamis
        ada_halaman_sebelumnya = indeks_awal > 0
        ada_halaman_berikutnya = indeks_akhir < total_data

        opsi_valid = pilihan_notifikasi(
            total_data,
            ada_halaman_sebelumnya,
            ada_halaman_berikutnya
        )

        OpsiNotif = CheckFailure_OpsiNotif(opsi_valid)

        if OpsiNotif == "1":
            KirimPesan_Notif(daftar_pengirim, indeks_awal + 1, indeks_akhir)
        elif OpsiNotif == "2":
            LihatDetailProfil_Notif(daftar_pengirim, df_profil, indeks_awal + 1, indeks_akhir)
        elif OpsiNotif == "3" and ada_halaman_berikutnya:
            indeks_awal += batas_per_halaman
        elif OpsiNotif == "4" and ada_halaman_sebelumnya:
            indeks_awal = max(0, indeks_awal - batas_per_halaman)


# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    fitur_notification()