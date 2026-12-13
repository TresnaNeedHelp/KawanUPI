import csv
import os

# Menentukan lokasi file CSV relatif terhadap struktur folder proyek
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_CSV = os.path.join(BASE_DIR, "data", "KawanUPI_Profile.csv")
KOLOM_CSV = ["User_ID", "NamaDisplay", "Angkatan", "Prodi", "Biodata"]


def muat_data_user(user_id):
    """Membaca data pengguna berdasarkan User_ID dari KawanUPI_Profile.csv."""
    if os.path.exists(FILE_CSV):
        with open(FILE_CSV, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["User_ID"] == user_id:
                    return row

    # Data default jika User_ID belum terdaftar di CSV
    return {
        "User_ID": user_id,
        "NamaDisplay": user_id.lstrip("@"),
        "Angkatan": "-",
        "Prodi": "-",
        "Biodata": "-",
    }


def simpan_data_user(user_data):
    """Menyimpan perubahan data pengguna ke KawanUPI_Profile.csv."""
    semua_data = []
    user_ditemukan = False

    if os.path.exists(FILE_CSV):
        with open(FILE_CSV, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["User_ID"] == user_data["User_ID"]:
                    semua_data.append(user_data)
                    user_ditemukan = True
                else:
                    semua_data.append(row)

    if not user_ditemukan:
        semua_data.append(user_data)

    os.makedirs(os.path.dirname(FILE_CSV), exist_ok=True)
    with open(FILE_CSV, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=KOLOM_CSV)
        writer.writeheader()
        writer.writerows(semua_data)


def tampilkan_profil(user_data):
    """Menampilkan data profil pribadi pengguna."""
    print("\n" + "=" * 40)
    print("             PROFIL PRIBADI")
    print("=" * 40)
    print(f"User ID  : {user_data.get('User_ID', '-')}")
    print(f"Nama     : {user_data.get('NamaDisplay', '-')}")
    print(f"Angkatan : {user_data.get('Angkatan', '-')}")
    print(f"Prodi    : {user_data.get('Prodi', '-')}")
    print(f"Biodata  : {user_data.get('Biodata', '-')}")
    print("=" * 40)


def edit_identitas(user_data):
    """Mengubah NamaDisplay, Angkatan, dan Prodi."""
    print("\n--- Edit Nama, Angkatan, Prodi ---")
    print("(Tekan Enter langsung jika tidak ingin mengubah)")

    nama_baru = input(f"Nama ({user_data.get('NamaDisplay', '')}): ").strip()
    angkatan_baru = input(f"Angkatan ({user_data.get('Angkatan', '')}): ").strip()
    prodi_baru = input(f"Prodi ({user_data.get('Prodi', '')}): ").strip()

    if nama_baru:
        user_data["NamaDisplay"] = nama_baru
    if angkatan_baru:
        user_data["Angkatan"] = angkatan_baru
    if prodi_baru:
        user_data["Prodi"] = prodi_baru

    simpan_data_user(user_data)
    print("\n[✓] Nama, Angkatan, dan Prodi berhasil diperbarui!")


def edit_biodata(user_data):
    """Mengubah Biodata pengguna."""
    print("\n--- Edit Biodata ---")
    print(f"Biodata saat ini: {user_data.get('Biodata', '-')}")
    biodata_baru = input("Masukkan biodata baru: ").strip()

    if biodata_baru:
        user_data["Biodata"] = biodata_baru
        simpan_data_user(user_data)
        print("\n[✓] Biodata berhasil diperbarui!")
    else:
        print("\n[!] Biodata tidak diubah.")


def menu_profil(user_id):
    """Menu utama profil pribadi."""
    user_data = muat_data_user(user_id)

    while True:
        tampilkan_profil(user_data)
        print("(1) Edit Nama, Angkatan, Prodi")
        print("(2) Edit Biodata")
        print("(3) Kembali ke menu awal")

        pilihan = input("\nPilih opsi (1/2/3): ").strip()

        if pilihan == "1":
            edit_identitas(user_data)
        elif pilihan == "2":
            edit_biodata(user_data)
        elif pilihan == "3":
            print("\nKembali ke menu awal...")
            break
        else:
            print("\n[!] Pilihan tidak valid. Silakan pilih 1, 2, atau 3.")


# Untuk mengetes langsung di terminal
if __name__ == "__main__":
    menu_profil("@tresna")
