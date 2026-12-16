import os
import pandas as pd
import module.account as account
import module.profile as profile

# keperluan akses csv
csvPesanTerkirim = "./data/KawanUPI_Interaction.csv"
csvProfile = "./data/KawanUPI_Profile.csv"
# keperluan input
OpsiHistory = ""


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

===========================================
""")


def pilihan_riwayat(total_data, ada_halaman_sebelumnya, ada_halaman_berikutnya):
    # [DIUBAH] Menambahkan opsi (2) Tarik kembali pesan terkirim dan menyesuaikan nomor opsi navigasi halaman
    print("\nPilihan Opsi")
    opsi_valid = []

    if total_data > 0:
        print("(1) Lihat detail profil seseorang di riwayat")
        print("(2) Tarik kembali pesan terkirim")  # [DITAMBAHKAN] Opsi tarik kembali pesan terkirim
        opsi_valid.extend(["1", "2"])  # [DIUBAH] Menambah "2" ke daftar opsi valid

    # Opsi navigasi halaman berikutnya hanya muncul jika masih ada data di halaman selanjutnya
    if ada_halaman_berikutnya:
        print("(3) Lanjut (halaman berikutnya)")  # [DIUBAH] Nomor opsi diubah dari (2) menjadi (3)
        opsi_valid.append("3")  # [DIUBAH]

    # Opsi navigasi halaman sebelumnya hanya muncul jika bukan berada di halaman pertama
    if ada_halaman_sebelumnya:
        print("(4) Kembali (halaman sebelumnya)")  # [DIUBAH] Nomor opsi diubah dari (3) menjadi (4)
        opsi_valid.append("4")  # [DIUBAH]

    print("(99) Kembali ke menu awal\n")
    opsi_valid.append("99")

    return opsi_valid


# cek input apakah valid atau tidak (opsi dinamis mengikuti halaman aktif)
def CheckFailure_OpsiHistory(opsi_valid):
    daftar_opsi_teks = ", ".join(opsi_valid)
    pilihan = ""

    # Loop validasi terus berjalan selama input tidak sesuai opsi halaman yang tersedia
    while pilihan not in opsi_valid:
        pilihan = input("Masukkan Pilihan Anda : ").strip()

        if pilihan not in opsi_valid:
            print(f"Error: Input tidak valid! Pilih {daftar_opsi_teks}.")

    return pilihan


# Validasi pemilihan nomor urut profil yang tampil pada halaman aktif saat ini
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


# cek input apakah valid atau tidak. (dipakai setelah opsi melihat detail profil di menu history)
def CheckFailure_OpsiDetail():
    input_valid = False
    pilihan = 0

    # Loop validasi terus berjalan hingga user memasukkan angka 99 untuk kembali
    while not input_valid:
        input_opsiHistory = input("Masukkan Pilihan Anda : ").strip()

        if input_opsiHistory.isdigit():
            pilihan = int(input_opsiHistory)
            if pilihan == 99:
                input_valid = True
            else:
                print("Error: Tidak ada opsi tersebut. Silakan pilih 99 untuk kembali.")
        else:
            print("Error: Input tidak valid! Harap masukkan angka 99.")

    return pilihan


# fitur lihat detail profil
def LihatDetailProfil(daftar_penerima, df_Profile, nomor_awal, nomor_akhir):
    indeks_tujuan = CheckFailure_PilihanProfil(nomor_awal, nomor_akhir)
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


# [DITAMBAHKAN] Menarik kembali pesan terkirim dan menghapus barisnya dari CSV interaksi (otomatis memengaruhi relasi)
def TarikPesan_History(semua_riwayat, df_PesanTerkirim, nomor_awal, nomor_akhir, kolom_waktu=None):
    indeks_tujuan = CheckFailure_PilihanProfil(nomor_awal, nomor_akhir)
    item_dipilih = semua_riwayat[indeks_tujuan]

    kolom_interaksi = list(df_PesanTerkirim.columns)
    kolom_penerima = kolom_interaksi[0]
    kolom_pengirim = kolom_interaksi[1]
    kolom_pesan = kolom_interaksi[2]

    penerima_target = item_dipilih[kolom_penerima].strip()
    pengirim_target = item_dipilih[kolom_pengirim].strip()
    pesan_target = item_dipilih[kolom_pesan].strip()
    waktu_target = item_dipilih[kolom_waktu].strip() if kolom_waktu and kolom_waktu in item_dipilih else ""

    print(f"\nPesan yang akan ditarik ke '{penerima_target}':")
    if kolom_waktu:
        print(f"Waktu    : {waktu_target if waktu_target else '-'}")
    print(f'Isi Pesan: "{pesan_target}"')

    konfirmasi = input("Yakin ingin menarik kembali pesan ini? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("Penarikan pesan dibatalkan.")
        input("Tekan Enter untuk melanjutkan...")
        return

    kondisi = (
        (df_PesanTerkirim[kolom_pengirim].str.strip() == pengirim_target) &
        (df_PesanTerkirim[kolom_penerima].str.strip() == penerima_target) &
        (df_PesanTerkirim[kolom_pesan].str.strip() == pesan_target)
    )
    if kolom_waktu and waktu_target:
        kondisi = kondisi & (df_PesanTerkirim[kolom_waktu].str.strip() == waktu_target)

    cocok_indeks = df_PesanTerkirim[kondisi].index

    if len(cocok_indeks) == 0:
        print("Data pesan tidak ditemukan di CSV.")
        input("Tekan Enter untuk melanjutkan...")
        return

    # Hitung urutan kemunculan pesan identik pada riwayat hingga indeks_tujuan agar hanya 1 baris yang terhapus
    posisi_ke = sum(
        1 for item in semua_riwayat[:indeks_tujuan + 1]
        if item[kolom_penerima].strip() == penerima_target
        and item[kolom_pengirim].strip() == pengirim_target
        and item[kolom_pesan].strip() == pesan_target
        and (not kolom_waktu or not waktu_target or item.get(kolom_waktu, "").strip() == waktu_target)
    )

    idx_dihapus = cocok_indeks[posisi_ke - 1] if posisi_ke <= len(cocok_indeks) else cocok_indeks[0]

    # Simpan perubahan CSV; cek_status_relasi() dan ambil_daftar_relasi() akan membaca ulang CSV secara otomatis
    df_terbaru = df_PesanTerkirim.drop(index=idx_dihapus).reset_index(drop=True)
    df_terbaru.to_csv(csvPesanTerkirim, index=False, encoding="utf-8")

    print("Pesan berhasil ditarik kembali. Status relasi akan menyesuaikan secara otomatis.")
    input("Tekan Enter untuk melanjutkan...")


# fitur history
def fitur_history():
    global OpsiHistory
    OpsiHistory = ""
    indeks_awal = 0
    batas_per_halaman = 5

    # Loop utama riwayat pesan terus berjalan hingga user memilih opsi 99 (kembali ke menu awal)
    while OpsiHistory != "99":
        clear_screen()

        # dapetin akun saat ini dari module account.py
        akun_aktif = account.currentUser.strip()

        # Baca ulang data CSV terbaru agar pesan yang baru dikirim atau ditarik langsung terupdate
        df_PesanTerkirim = pd.read_csv(csvPesanTerkirim, dtype=str).fillna("")
        df_PesanTerkirim.columns = df_PesanTerkirim.columns.str.strip()

        df_Profile = pd.read_csv(csvProfile, dtype=str).fillna("")
        df_Profile.columns = df_Profile.columns.str.strip()

        # Ambil nama kolom secara dinamis dari header CSV
        kolom_interaksi = list(df_PesanTerkirim.columns)
        kolom_penerima = kolom_interaksi[0]
        kolom_pengirim = kolom_interaksi[1]
        kolom_pesan = kolom_interaksi[2]
        # Ambil kolom Waktu jika tersedia di CSV
        kolom_waktu = kolom_interaksi[3] if len(kolom_interaksi) > 3 else None

        kolom_profil = list(df_Profile.columns)
        kolom_id = kolom_profil[0]
        kolom_nama = kolom_profil[1]

        # Sertakan kolom_waktu saat memfilter riwayat pesan terkirim
        kolom_ambil = [kolom_penerima, kolom_pengirim, kolom_pesan]
        if kolom_waktu:
            kolom_ambil.append(kolom_waktu)

        # Ambil baris riwayat dengan Pengirim == akun_aktif
        hasil_riwayat = df_PesanTerkirim[
            df_PesanTerkirim[kolom_pengirim].str.strip() == akun_aktif
        ][kolom_ambil]

        semua_riwayat = hasil_riwayat.to_dict(orient="records")
        total_data = len(semua_riwayat)

        # Jaga agar indeks_awal tetap valid jika jumlah data berubah
        if indeks_awal >= total_data:
            indeks_awal = 0

        # 1. Tampilan Header
        tampilan_header_riwayat()

        # 2. Tampilan Isi Riwayat Pesan (maksimal 5 pesan terkirim per halaman)
        daftar_penerima = []
        indeks_akhir = 0

        if total_data == 0:
            print(f"Riwayat Pesan Terkirim ({akun_aktif}):")
            print("Belum ada riwayat pesan terkirim.\n")
        else:
            # Loop mengumpulkan seluruh ID penerima agar nomor profil konsisten di semua halaman
            for item in semua_riwayat:
                daftar_penerima.append(item[kolom_penerima].strip())

            # Menentukan batas akhir indeks potongan data untuk halaman saat ini
            indeks_akhir = min(indeks_awal + batas_per_halaman, total_data)
            potongan_riwayat = semua_riwayat[indeks_awal:indeks_akhir]

            print(f"============ RIWAYAT ({akun_aktif}) ============")
            print("Jumlah riwayat ditemukan :", total_data)
            print(f"Menampilkan riwayat      : {indeks_awal + 1} - {indeks_akhir} dari {total_data}\n")

            # Loop menampilkan maksimal 5 pesan terkirim pada halaman aktif
            for nomor, row in enumerate(potongan_riwayat, start=indeks_awal + 1):
                id_penerima = row[kolom_penerima].strip()
                isi_pesan = row[kolom_pesan].strip()
                # Ambil nilai waktu pesan terkirim
                waktu_pesan = row[kolom_waktu].strip() if kolom_waktu and row[kolom_waktu].strip() else "-"

                cocok_profil = df_Profile[df_Profile[kolom_id].str.strip().str.lower() == id_penerima.lower()]

                # Ubah tabel hasil filter jadi list dictionary biar gampang dibaca per baris
                daftar_cocok = cocok_profil.to_dict(orient="records")

                if len(daftar_cocok) > 0 and daftar_cocok[0][kolom_nama].strip():
                    nama_tampil = daftar_cocok[0][kolom_nama].strip()
                else:
                    nama_tampil = id_penerima

                print(f"==================== PROFIL {nomor} ====================")
                print(f"Nama     : {nama_tampil}")
                print(f"Waktu    : {waktu_pesan}")  # Tampilkan tanggal & jam
                print("Isi Pesan:")
                print(f'"{isi_pesan}"\n')

        # 3. Bagian Pilihan Opsi dengan navigasi halaman dinamis
        ada_halaman_sebelumnya = indeks_awal > 0
        ada_halaman_berikutnya = indeks_akhir < total_data

        opsi_valid = pilihan_riwayat(
            total_data,
            ada_halaman_sebelumnya,
            ada_halaman_berikutnya
        )

        OpsiHistory = CheckFailure_OpsiHistory(opsi_valid)

        if OpsiHistory == "1":
            LihatDetailProfil(daftar_penerima, df_Profile, indeks_awal + 1, indeks_akhir)
        elif OpsiHistory == "2":  # [DITAMBAHKAN] Memanggil fitur tarik kembali pesan terkirim
            TarikPesan_History(semua_riwayat, df_PesanTerkirim, indeks_awal + 1, indeks_akhir, kolom_waktu)
        elif OpsiHistory == "3" and ada_halaman_berikutnya:  # [DIUBAH] Nomor opsi berpindah dari "2" ke "3"
            indeks_awal += batas_per_halaman
        elif OpsiHistory == "4" and ada_halaman_sebelumnya:  # [DIUBAH] Nomor opsi berpindah dari "3" ke "4"
            indeks_awal = max(0, indeks_awal - batas_per_halaman)


# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    fitur_history()