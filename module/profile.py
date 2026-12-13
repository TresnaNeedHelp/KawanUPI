import os
import pandas as pd
import module.account as account

csvProfil = "./data/KawanUPI_Profile.csv"
currentUser = account.currentUser


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def _baca_profil_csv():
    # Pastikan file dan direktori tersedia
    folder_data = os.path.dirname(csvProfil)
    if folder_data and not os.path.exists(folder_data):
        os.makedirs(folder_data)

    kolom_standar = ["User_ID", "Nama", "Angkatan", "Prodi", "Biodata", "Kontak"]

    if not os.path.exists(csvProfil) or os.path.getsize(csvProfil) == 0:
        df_kosong = pd.DataFrame(columns=kolom_standar)
        df_kosong.to_csv(csvProfil, index=False, encoding="utf-8")
        return df_kosong

    df = pd.read_csv(csvProfil, dtype=str).fillna("")
    df.columns = df.columns.str.strip()
    return df


def _simpan_profil_csv(df_profil):
    df_profil.to_csv(csvProfil, index=False, encoding="utf-8")


def tampilan_profil(user_id, data_row):
    print(rf"""
 _  __                     _   _ ___ ___ 
| |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
| ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
|_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
        | _ \_ _ ___  / __|(_) | ___        
        |  _/ '_/ _ \/ _|| | | / -_)       
        |_| |_| \___/\__|_|_|_\___|       
    """)
    print(f"Profil Akun : {user_id}")
    print("============================================")

    if data_row is None:
        print("Status      : Profil belum dilengkapi.")
        print("Nama        : -")
        print("Angkatan    : -")
        print("Prodi       : -")
        print("Biodata     : -")
        print("Kontak      : -")
    else:
        print(f"Nama        : {str(data_row.get('Nama', '')).strip()}")
        print(f"Angkatan    : {str(data_row.get('Angkatan', '')).strip()}")
        print(f"Prodi       : {str(data_row.get('Prodi', '')).strip()}")
        print(f"Biodata     : {str(data_row.get('Biodata', '')).strip()}")
        print(f"Kontak      : {str(data_row.get('Kontak', '')).strip()}")

    print("============================================")


def pilihan_profil():
    print("""
Pilihan Opsi
(1) Perbarui / lengkapi profil pribadi
(99) Kembali ke menu utama
""")


def minta_opsi_profil():
    pilihan = ""

    # Loop validasi terus berjalan hingga pengguna memasukkan "1" atau "99"
    while pilihan not in ("1", "99"):
        pilihan = input("Masukkan Pilihan Anda: ").strip()
        if pilihan not in ("1", "99"):
            print("Error: Opsi tidak tersedia! Silakan pilih 1 atau 99.")

    return pilihan


def perbarui_profil(user_id):
    clear_screen()
    print("=== Lengkapi / Perbarui Profil Pribadi ===")
    print(f"User_ID : {user_id}\n")

    nama = ""
    # Loop memastikan Nama tidak kosong
    while nama == "":
        nama = input("Nama lengkap : ").strip()
        if nama == "":
            print("Error: Nama tidak boleh kosong.")

    angkatan = ""
    # Loop memastikan Angkatan tidak kosong
    while angkatan == "":
        angkatan = input("Angkatan     : ").strip()
        if angkatan == "":
            print("Error: Angkatan tidak boleh kosong.")

    prodi = ""
    # Loop memastikan Prodi tidak kosong
    while prodi == "":
        prodi = input("Prodi        : ").strip()
        if prodi == "":
            print("Error: Prodi tidak boleh kosong.")

    biodata = input("Biodata      : ").strip()
    kontak = ""
    # Loop memastikan Kontak tidak kosong
    while kontak == "":
        kontak = input("Kontak       : ").strip()
        if kontak == "":
            print("Error: Kontak tidak boleh kosong.")

    df_profil = _baca_profil_csv()
    kolom_id = df_profil.columns[0]
    mask = df_profil[kolom_id].astype(str).str.strip() == str(user_id).strip()

    if mask.any():
        idx = df_profil[mask].index[0]
        df_profil.loc[idx, "Nama"] = nama
        df_profil.loc[idx, "Angkatan"] = angkatan
        df_profil.loc[idx, "Prodi"] = prodi
        df_profil.loc[idx, "Biodata"] = biodata
        df_profil.loc[idx, "Kontak"] = kontak
        _simpan_profil_csv(df_profil)
    else:
        # Cek apakah akhir file sudah memiliki baris baru (\n) sebelum menambah baris baru
        if os.path.exists(csvProfil) and os.path.getsize(csvProfil) > 0:
            with open(csvProfil, mode="r", encoding="utf-8") as f_cek:
                isi_file = f_cek.read()
                if len(isi_file) > 0 and isi_file[-1] != "\n":
                    with open(csvProfil, mode="a", encoding="utf-8") as f_enter:
                        f_enter.write("\n")

        baris_baru = pd.DataFrame([{
            "User_ID": user_id,
            "Nama": nama,
            "Angkatan": angkatan,
            "Prodi": prodi,
            "Biodata": biodata,
            "Kontak": kontak
        }])
        baris_baru.to_csv(csvProfil, mode="a", header=False, index=False, encoding="utf-8")

    print("\nProfil berhasil disimpan!")
    input("Tekan Enter untuk kembali ke halaman profil...")


def fitur_profile():
    global currentUser
    currentUser = account.currentUser

    if not currentUser:
        print("Error: Belum ada akun yang login. Silakan login terlebih dahulu.")
        input("Tekan Enter untuk kembali...")
        return

    opsi = ""

    # Loop halaman profil berjalan terus hingga pengguna memilih 99 untuk kembali ke KawanUPI.py
    while opsi != "99":
        clear_screen()
        df_profil = _baca_profil_csv()
        kolom_id = df_profil.columns[0]
        cocok = df_profil[df_profil[kolom_id].astype(str).str.strip() == str(currentUser).strip()]

        data_row = cocok.iloc[0].to_dict() if not cocok.empty else None
        tampilan_profil(currentUser, data_row)
        pilihan_profil()
        opsi = minta_opsi_profil()

        if opsi == "1":
            perbarui_profil(currentUser)


if __name__ == "__main__":
    fitur_profile()