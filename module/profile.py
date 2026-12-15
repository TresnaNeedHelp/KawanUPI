import os
import pandas as pd
import module.account as account
import module.setting as setting

# Keperluan akses csv 
csvProfil = "./data/KawanUPI_Profile.csv"
csvInteraksi = "./data/KawanUPI_Interaction.csv"

# Membersihkan layar terminal
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Membaca file KawanUPI_Interaction.csv dan memvalidasi ketersediaan isi serta kolomnya
def _baca_data_interaksi():
    if not os.path.exists(csvInteraksi) or os.path.getsize(csvInteraksi) == 0:
        return None

    df_interaksi = pd.read_csv(csvInteraksi, dtype=str).fillna("")
    df_interaksi.columns = df_interaksi.columns.str.strip()

    if len(df_interaksi.columns) < 2:
        return None

    return df_interaksi


# Mengecek apakah dua user sudah saling berkirim pesan (relasi dua arah / mutual)
def cek_status_relasi(user_pertama, user_kedua):
    user_a = str(user_pertama).strip().lower()
    user_b = str(user_kedua).strip().lower()

    # Batalkan pengecekan jika input kosong atau membandingkan akun dengan dirinya sendiri
    if not user_a or not user_b or user_a == user_b:
        return False

    df_interaksi = _baca_data_interaksi()
    if df_interaksi is None:
        return False

    # Ambil nama kolom secara dinamis dari header CSV
    kolom_interaksi = list(df_interaksi.columns)
    kolom_penerima = kolom_interaksi[0]
    kolom_pengirim = kolom_interaksi[1]
    kolom_pesan = kolom_interaksi[2] if len(kolom_interaksi) >= 3 else None

    a_ke_b = False
    b_ke_a = False

    # Loop memeriksa seluruh baris interaksi untuk memastikan ada pesan dua arah antara user_a dan user_b
    for _, row in df_interaksi.iterrows():
        penerima = str(row[kolom_penerima]).strip().lower()
        pengirim = str(row[kolom_pengirim]).strip().lower()
        pesan = str(row[kolom_pesan]).strip() if kolom_pesan is not None else "ada"

        if not penerima or not pengirim or not pesan:
            continue

        if pengirim == user_a and penerima == user_b:
            a_ke_b = True

        if pengirim == user_b and penerima == user_a:
            b_ke_a = True

        # Langsung kembalikan True jika kedua arah pesan sudah terpenuhi
        if a_ke_b and b_ke_a:
            return True

    return False


# Mengambil daftar seluruh username yang sudah berelasi (saling berbalas pesan) dengan user aktif
def ambil_daftar_relasi(username):
    user_aktif = str(username).strip()
    if not user_aktif:
        return []

    df_interaksi = _baca_data_interaksi()
    if df_interaksi is None:
        return []

    kolom_interaksi = list(df_interaksi.columns)
    kolom_penerima = kolom_interaksi[0]
    kolom_pengirim = kolom_interaksi[1]

    kandidat_map = {}

    # Loop mengumpulkan kandidat pengguna unik yang pernah berinteraksi dengan user_aktif
    for _, row in df_interaksi.iterrows():
        penerima = str(row[kolom_penerima]).strip()
        pengirim = str(row[kolom_pengirim]).strip()

        for calon in (penerima, pengirim):
            if calon and calon.lower() != user_aktif.lower():
                kunci = calon.lower()
                if kunci not in kandidat_map:
                    kandidat_map[kunci] = calon

    daftar_relasi = []

    # Loop mengecek status relasi setiap kandidat menggunakan fungsi cek_status_relasi
    for kunci in sorted(kandidat_map.keys()):
        nama_akun = kandidat_map[kunci]
        if cek_status_relasi(user_aktif, nama_akun):
            daftar_relasi.append(nama_akun)

    return daftar_relasi


# Menampilkan antarmuka header dan detail biodata profil pengguna aktif
def tampilan_profile(username, nama, angkatan, prodi, kontak, biodata):
    print(rf"""
 _  __                     _   _ ___ ___ 
| |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
| ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
|_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
     __  __        ___          __ _ _     
    |  \/  |_  _  | _ \_ _ ___ / _(_) |___ 
    | |\/| | || | |  _/ '_/ _ \  _| | / -_)
    |_|  |_|\_, | |_| |_| \___/_| |_|_\___|
            |__/                           

Profil Saya ({username})
============================================
Nama     : {nama}
Angkatan : {angkatan}
Prodi    : {prodi}
Kontak   : {kontak}

Biodata:
{biodata}
============================================
    """)


# Menampilkan daftar pilihan menu pada halaman profil
def pilihan_profile():
    print("""Pilihan Opsi
(1) Update profile
(2) Daftar relasi
(3) Setting
(99) Kembali ke main menu
""")


# Memvalidasi input pilihan menu profil agar hanya menerima angka 1, 2, atau 99
def CheckFailure_OpsiProfile():
    input_valid = False
    pilihan = 0

    # Loop validasi terus berjalan hingga user memasukkan angka 1, 2, atau 99
    while not input_valid:
        raw_input = input("Masukkan Pilihan Anda: ").strip()

        if raw_input.isdigit():
            pilihan = int(raw_input)
            if pilihan in (1, 2, 3, 99):
                input_valid = True
            else:
                print("Error: Opsi tidak tersedia! Silakan pilih 1, 2, atau 99.")
        else:
            print("Error: Input tidak valid! Harap masukkan angka (1, 2, atau 99).")

    return pilihan


# Menampilkan daftar teman yang sudah berelasi beserta informasi kontak lengkapnya
def tampilkan_daftar_relasi(username):
    clear_screen()
    print(rf"""
  _  __                     _   _ ___ ___ 
 | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
 | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
 |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
     ___     _      _   _  
    | _ \___| |__ _| |_(_)___ _ _  ___    
    |   / -_) / _` |  _| / _ \ ' \(_-<    
    |_|_\___|_\__,_|\__|_\___/_||_/__/ 

Daftar Relasi
============================================
    """)

    relasi_list = ambil_daftar_relasi(username)

    if not relasi_list:
        print("Belum ada relasi (belum ada pengguna yang saling berkirim pesan dengan Anda).")
    else:
        # Baca data profil mahasiswa dari CSV
        df_profil = pd.read_csv(csvProfil, dtype=str).fillna("")
        df_profil.columns = df_profil.columns.str.strip()

        # Ambil nama kolom secara dinamis dari header CSV
        kolom_profil = list(df_profil.columns)
        kolom_id = kolom_profil[0]
        kolom_nama = kolom_profil[1]
        kolom_angkatan = kolom_profil[2]
        kolom_prodi = kolom_profil[3]
        kolom_kontak = kolom_profil[5]

        print(f"Total Relasi: {len(relasi_list)}\n")

        # Loop menampilkan setiap akun yang berstatus relasi tanpa menampilkan User_ID
        for nomor, rekan in enumerate(relasi_list, start=1):
            cocok = df_profil[df_profil[kolom_id].str.strip().str.lower() == rekan.strip().lower()]
            # Konversi hasil filter ke list dictionary agar mudah diakses per baris
            daftar_cocok = cocok.to_dict(orient="records")

            # Ambil detail profil rekan jika ditemukan di CSV, atau gunakan nilai default
            if len(daftar_cocok) > 0:
                baris = daftar_cocok[0]
                nama_rekan = baris[kolom_nama].strip() if baris[kolom_nama].strip() else "Pengguna KawanUPI"
                angkatan_rekan = baris[kolom_angkatan].strip() if baris[kolom_angkatan].strip() else "-"
                prodi_rekan = baris[kolom_prodi].strip() if baris[kolom_prodi].strip() else "-"
                kontak_rekan = baris[kolom_kontak].strip() if baris[kolom_kontak].strip() else "-"
            else:
                nama_rekan = "Pengguna KawanUPI"
                angkatan_rekan = "-"
                prodi_rekan = "-"
                kontak_rekan = "-"

            print(f"{nomor}. {nama_rekan}")
            print(f"   Status   : Relasi")
            print(f"   Angkatan : {angkatan_rekan}")
            print(f"   Prodi    : {prodi_rekan}")
            print(f"   Kontak   : {kontak_rekan}")
            print("--------------------------------------------")

    input("\nTekan Enter untuk kembali ke halaman profil...")


# Memperbarui data biodata dan kontak pengguna aktif lalu menyimpannya ke KawanUPI_Profile.csv
def update_profile(username):
    clear_screen()
    print(rf"""
             _  __                     _   _ ___ ___ 
            | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
            | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
            |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
     _   _          _      _         ___          __ _ _     
    | | | |_ __  __| |__ _| |_ ___  | _ \_ _ ___ / _(_) |___ 
    | |_| | '_ \/ _` / _` |  _/ -_) |  _/ '_/ _ \  _| | / -_)
     \___/| .__/\__,_\__,_|\__\___| |_| |_| \___/_| |_|_\___|
        |_|                                                

Update Profil untuk Akun '{username}'
====================================================================
    """)

    # 1. Input Nama Display (boleh pakai spasi, tidak boleh kosong)
    nama_display = ""
    # Loop validasi terus berjalan hingga user mengisi Nama Display
    while nama_display == "":
        nama_display = input("Nama Display (boleh pakai spasi, tekan enter jika sudah) : ").strip()
        if nama_display == "":
            print("Nama Display tidak boleh kosong!")

    # 2. Input Angkatan (2 digit, misal 2026 -> 26)
    angkatan = ""
    angkatan_valid = False
    # Loop validasi terus berjalan hingga user memasukkan 2 digit angka angkatan
    while not angkatan_valid:
        angkatan = input("Angkatan (2 digit, misal 2026 menjadi 26) : ").strip()
        if angkatan.isdigit() and len(angkatan) == 2:
            angkatan_valid = True
        else:
            print("Format salah! Masukkan 2 digit angka saja (contoh: 26 untuk 2026).")

    # 3. Pilih Prodi berdasarkan angka 1 - 5
    daftar_prodi = {
        "1": "Rekayasa Perangkat Lunak",
        "2": "Pendidikan Multimedia",
        "3": "Pendidikan Guru Sekolah Dasar",
        "4": "Pendidikan Guru Pendidikan Anak Usia Dini",
        "5": "Teknik Komputer"
    }

    print("\nPilih Program Studi:")
    print("(1) Rekayasa Perangkat Lunak")
    print("(2) Pendidikan Multimedia")
    print("(3) Pendidikan Guru Sekolah Dasar")
    print("(4) Pendidikan Guru Pendidikan Anak Usia Dini")
    print("(5) Teknik Komputer")

    pilihan_prodi = ""
    # Loop validasi terus berjalan hingga user mengetik angka 1 sampai 5
    while pilihan_prodi not in daftar_prodi:
        pilihan_prodi = input("Masukkan angka Prodi (1-5) : ").strip()
        if pilihan_prodi not in daftar_prodi:
            print("Pilihan tidak tersedia! Ketik angka 1, 2, 3, 4, atau 5.")

    prodi = daftar_prodi[pilihan_prodi]

    # 4. Input Biodata (diakhiri dengan Enter)
    biodata = ""
    # Loop validasi terus berjalan hingga user mengisi biodata singkat
    while biodata == "":
        biodata = input("\nBiodata (akhiri dengan Enter) : ").strip()
        if biodata == "":
            print("Biodata tidak boleh kosong!")

    # 5. Input Kontak
    kontak = ""
    # Loop validasi terus berjalan hingga user mengisi informasi kontak
    while kontak == "":
        kontak = input("Kontak (misal IG: @username / WA: 08xxx) : ").strip()
        if kontak == "":
            print("Kontak tidak boleh kosong!")

    # Baca CSV profil, perbarui baris milik user aktif
    df_profile = pd.read_csv(csvProfil, dtype=str).fillna("")
    df_profile.columns = df_profile.columns.str.strip()

    # Ambil nama kolom secara dinamis dari header CSV
    kolom_csv = list(df_profile.columns)
    kolom_id = kolom_csv[0]
    kolom_nama = kolom_csv[1]
    kolom_angkatan = kolom_csv[2]
    kolom_prodi = kolom_csv[3]
    kolom_biodata = kolom_csv[4]
    kolom_kontak = kolom_csv[5]

    # Cari baris yang sesuai dengan username akun yang sedang aktif
    mask_user = df_profile[kolom_id].str.strip() == username.strip()

    # Timpa data lama jika user sudah punya profil, atau tambahkan baris baru jika belum ada
    if len(df_profile[mask_user]) > 0:
        df_profile.loc[mask_user, kolom_nama] = nama_display
        df_profile.loc[mask_user, kolom_angkatan] = angkatan
        df_profile.loc[mask_user, kolom_prodi] = prodi
        df_profile.loc[mask_user, kolom_biodata] = biodata
        df_profile.loc[mask_user, kolom_kontak] = kontak
    else:
        baris_baru = pd.DataFrame(
            [[username, nama_display, angkatan, prodi, biodata, kontak]],
            columns=kolom_csv
        )
        df_profile = pd.concat([df_profile, baris_baru], ignore_index=True)

    # Simpan kembali seluruh perubahan DataFrame ke KawanUPI_Profile.csv
    df_profile.to_csv(csvProfil, index=False, encoding="utf-8")

    print("\nProfil berhasil diperbarui!")
    input("Tekan Enter untuk kembali melihat profil...")


# Fungsi utama untuk menjalankan alur fitur profil pengguna
def fitur_profile():
    opsi_profile = 0

    # Loop utama menu profile terus berjalan hingga user memilih 99 (kembali ke main menu)
    while opsi_profile != 99:
        clear_screen()

        # Ambil username aktif dan baca data profil terbaru dari CSV
        akun_aktif = account.currentUser.strip()
        df_profile = pd.read_csv(csvProfil, dtype=str).fillna("")
        df_profile.columns = df_profile.columns.str.strip()

        kolom_csv = list(df_profile.columns)
        kolom_id = kolom_csv[0]
        kolom_nama = kolom_csv[1]
        kolom_angkatan = kolom_csv[2]
        kolom_prodi = kolom_csv[3]
        kolom_biodata = kolom_csv[4]
        kolom_kontak = kolom_csv[5]

        # Filter data profil milik akun yang sedang login lalu ubah ke list dictionary
        data_user = df_profile[df_profile[kolom_id].str.strip() == akun_aktif]
        daftar_user = data_user.to_dict(orient="records")

        # Tampilkan tanda "-" jika profil belum diisi, atau muat nilai profil yang tersimpan
        if len(daftar_user) == 0:
            print(f"Data profil untuk '{akun_aktif}' belum ditemukan.")
            nama = "-"
            angkatan = "-"
            prodi = "-"
            biodata = "-"
            kontak = "-"
        # jika isi list dari "daftar user" tidak sama dengan 0
        else:
            row = daftar_user[0]
            nama = row[kolom_nama].strip() if row[kolom_nama].strip() else "-"
            angkatan = row[kolom_angkatan].strip() if row[kolom_angkatan].strip() else "-"
            prodi = row[kolom_prodi].strip() if row[kolom_prodi].strip() else "-"
            biodata = row[kolom_biodata].strip() if row[kolom_biodata].strip() else "-"
            kontak = row[kolom_kontak].strip() if row[kolom_kontak].strip() else "-"

        # Tampilkan halaman profil dan proses pilihan menu dari user
        tampilan_profile(akun_aktif, nama, angkatan, prodi, kontak, biodata)
        pilihan_profile()
        opsi_profile = CheckFailure_OpsiProfile()

        if opsi_profile == 1:
            update_profile(akun_aktif)
        elif opsi_profile == 2:
            tampilkan_daftar_relasi(akun_aktif)
        elif opsi_profile == 3:
            status_setting = setting.fitur_setting()
            if status_setting == "logout":
                opsi_profile = 99


# Pastikan fungsi tidak otomatis berjalan saat modul di-import oleh file lain
if __name__ == "__main__":
    fitur_profile()
