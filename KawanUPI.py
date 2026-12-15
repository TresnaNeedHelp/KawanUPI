import os
import pandas as pd

# Import semua fitur dari folder module
import module.account as account
import module.matching as matching
import module.find as find
import module.notification as notification
import module.history as history
import module.profile as profile
import module.setting as setting


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def cek_dan_lengkapi_profile(username):
    csv_profile = "./data/KawanUPI_Profile.csv"
    df_profile = pd.read_csv(csv_profile, dtype=str)
    df_profile.columns = df_profile.columns.str.strip()

    # Cek apakah user_ID (username) sudah terdaftar di kolom pertama KawanUPI_Profile.csv
    sudah_ada = username.strip() in df_profile.iloc[:, 0].str.strip().values

    if sudah_ada:
        return

    clear_screen()
    print(rf"""
        _  __                     _   _ ___ ___ 
        | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
        | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
        |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
   ___                 _     _          ___          __ _ _     
  / __|___ _ __  _ __ | |___| |_ ___   | _ \_ _ ___ / _(_) |___ 
 | (__/ _ \ '  \| '_ \| / -_)  _/ -_)  |  _/ '_/ _ \  _| | / -_)
  \___\___/_|_|_| .__/|_\___|\__\___|  |_| |_| \___/_| |_|_\___|
                |_|                                             

Akun '{username}' belum memiliki data profil.
Apakah Anda ingin melengkapi profil sekarang?
(1) Ya, lengkapi profil sekarang
(2) Lewati dulu (bisa dilengkapi nanti di menu My Profile -> Update profile)
====================================================================
    """)

    pilihan_awal = ""
    # Loop validasi terus berjalan hingga user memilih angka 1 atau 2
    while pilihan_awal not in ("1", "2"):
        pilihan_awal = input("Masukan pilihan (1/2) : ").strip()
        if pilihan_awal not in ("1", "2"):
            print("Pilihan tidak valid! Ketik 1 untuk melengkapi ketik 2 untuk melewati.")
    
    # Jika user memilih 2, lewati pembuatan profil dan langsung masuk ke main_menu
    if pilihan_awal == "2":
        print("\nPengisian profil dilewati. Anda dapat melengkapinya kapan saja di menu My Profile.")
        input("Tekan Enter untuk masuk ke menu utama...")
        return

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

    # Cek apakah akhir file CSV sudah memiliki baris baru (\n) tanpa .seek()
    if os.path.exists(csv_profile) and os.path.getsize(csv_profile) > 0:
        with open(csv_profile, mode="r", encoding="utf-8") as f_cek:
            isi_file = f_cek.read()
            if len(isi_file) > 0 and isi_file[-1] != "\n":
                with open(csv_profile, mode="a", encoding="utf-8") as f_enter:
                    f_enter.write("\n")

    # Simpan 1 baris profil baru ke KawanUPI_Profile.csv
    # Urutan kolom: User_ID, Nama, Angkatan, Prodi, Biodata, Kontak
    baris_profil = pd.DataFrame([[username, nama_display, angkatan, prodi, biodata, kontak]])
    baris_profil.to_csv(csv_profile, mode="a", header=False, index=False, encoding="utf-8")

    print("\nProfil berhasil disimpan! Selamat datang di KawanUPI.")
    input("Tekan Enter untuk masuk ke menu utama...")


def main_menu(id_user):
    sedang_login = True
    keluar_aplikasi = False

    # Loop menu utama berjalan terus selama user belum melakukan log out dari menu Setting
    while sedang_login:
        clear_screen()
        print(rf"""
     _  __                     _   _ ___ ___ 
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
     __  __      _      __  __               
    |  \/  |__ _(_)_ _ |  \/  |___ _ _ _  _  
    | |\/| / _` | | ' \| |\/| / -_) ' \ || | 
    |_|  |_\__,_|_|_||_|_|  |_\___|_||_\_,_| 
                                            

            Akun saat ini: {id_user}

Selamat Datang di KawanUPI!
1. Match (For You)
2. Find
3. Notification
4. History
5. My Profile
6. Keluar Aplikasi
         """)
# 6. Setting

        pilihan = input("\nPilih Opsi : ").strip()

        if pilihan == "1":
            matching.currentPengirim = id_user
            matching.fitur_match()

        elif pilihan == "2":
            find.currentUser = id_user
            find.fitur_find()

        elif pilihan == "3":
            notification.currentAccount = id_user
            notification.fitur_notification()

        elif pilihan == "4":
            history.currentAccount = id_user
            history.fitur_history()

        elif pilihan == "5":
            profile.fitur_profile()
            if account.currentUser == "":
                sedang_login = False

        elif pilihan == "6":
            clear_screen()
            print(r"""
         _____ _   _   ___   _   _  _   ____   _______ _   _ 
        |_   _| | | | / _ \ | \ | || | / /\ \ / /  _  | | | |
          | | | |_| |/ /_\ \|  \| || |/ /  \ V /| | | | | | |
          | | |  _  ||  _  || . ` ||    \   \ / | | | | | | |
          | | | | | || | | || |\  || |\  \  | | \ \_/ / |_| |
          \_/ \_| |_/\_| |_/\_| \_/\_| \_/  \_/  \___/ \___/ 
          """)
            sedang_login = False
            keluar_aplikasi = True

        # elif pilihan == "6":
        #     setting.currentUser = id_user
        #     status_setting = setting.fitur_setting()
        #     if status_setting == "logout":
        #         sedang_login = False

        else:
            print("Input tidak valid! Silakan pilih menu 1 sampai 6.")
            input("Tekan Enter untuk melanjutkan...")

    return "exit" if keluar_aplikasi else "logout"


def start_app():
    select = ""

    sesi_aktif = account.cek_session()
    if sesi_aktif is not None:
        cek_dan_lengkapi_profile(sesi_aktif)
        hasil_menu = main_menu(sesi_aktif)
        if hasil_menu == "exit":
            return

    # Loop menu awal berjalan terus hingga user memilih 3 (Exit)
    while select != "3":
        clear_screen()
        print(r"""
         _   __                          _   _______ _____ 
        | | / /                         | | | | ___ \_   _|
        | |/ /  __ ___      ____ _ _ __ | | | | |_/ / | |  
        |    \ / _` \ \ /\ / / _` | '_ \| | | |  __/  | |  
        | |\  \ (_| |\ V  V / (_| | | | | |_| | |    _| |_ 
        \_| \_/\__,_| \_/\_/ \__,_|_| |_|\___/\_|    \___/ 

                            CARI KAWAN                                          
        """)
        print("(1) Masuk")
        print("(2) Daftar")
        print("(3) Keluar aplikasi")

        select = input("\nPilih salah satu menu : ").strip()

        if select == "1":
            id_user = account.fitur_login()
            if id_user is not None:
                cek_dan_lengkapi_profile(id_user)
                hasil_menu = main_menu(id_user)
                if hasil_menu == "exit":
                    return

        elif select == "2":
            id_user = account.fitur_register()
            if id_user is not None:
                cek_dan_lengkapi_profile(id_user)
                hasil_menu = main_menu(id_user)
                if hasil_menu == "exit":
                    return

        elif select == "3":
            clear_screen()
            print(r"""
           _____ _   _   ___   _   _  _   ____   _______ _   _ 
          |_   _| | | | / _ \ | \ | || | / /\ \ / /  _  | | | |
            | | | |_| |/ /_\ \|  \| || |/ /  \ V /| | | | | | |
            | | |  _  ||  _  || . ` ||    \   \ / | | | | | | |
            | | | | | || | | || |\  || |\  \  | | \ \_/ / |_| |
            \_/ \_| |_/\_| |_/\_| \_/\_| \_/  \_/  \___/ \___/ 
            """)

        else:
            print("Input tidak valid! Silakan pilih 1, 2, atau 3.")
            input("Tekan Enter untuk melanjutkan...")


if __name__ == "__main__":
    try:
        start_app()  # Ganti dengan nama fungsi utama KawanUPI milikmu
    except KeyboardInterrupt:
        print("\nAplikasi ditutup.") 
        # antisipasi CTRL+C