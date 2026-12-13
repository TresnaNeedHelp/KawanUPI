import os
import pandas as pd
import module.account as account
import module.profile as profile

# keperluan akses csv
# Mengambil lokasi folder utama proyek (satu tingkat di atas folder module)
folderProyek = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Lokasi file CSV di dalam folder data
csvProfil = os.path.join(folderProyek, "data", "KawanUPI_Profile.csv")
csvInteraksi = os.path.join(folderProyek, "data", "KawanUPI_Interaction.csv")

# menyimpan data profil
dataProfil = []

OpsiMenu = 0
hasilPencarian = []


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def tampilan_Pencarian():
    print(rf"""
 _  __                     _   _ ___ ___ 
| |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
| ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
|_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
        / __| ___ __ _ _ _ __| |_            
        \__ \/ -_) _` | '_/ _| ' \           
        |___/\___\__,_|_| \__|_||_|          

=========================================
    """)


def Pilihan_Pencarian():
    print("""
Pilihan Opsi
(1) Pencarian berdasarkan kategori
(2) Pencarian berdasarkan string
(99) Kembali ke menu awal
    """)


def CheckFailure_OpsiPencarian():
    pilihan = ""

    # Loop validasi terus berjalan selama input bukan 1, 2, atau 99
    while pilihan not in ("1", "2", "99"):
        pilihan = input("Masukkan Pilihan Anda : ").strip()

        if pilihan not in ("1", "2", "99"):
            print("Error: Input tidak valid! Pilih 1, 2, atau 99.")

    return int(pilihan)


def PencarianKategori():
    print("""
Pilihan Kategori
(1) Angkatan
(2) Prodi
    """)

    kategori = ""

    # Loop validasi terus berjalan selama input bukan 1 atau 2
    while kategori not in ("1", "2"):
        kategori = input("Pilih kategori : ").strip()

        if kategori not in ("1", "2"):
            print("Error: Kategori tidak valid! Pilih 1 atau 2.")

    if kategori == "1":
        kolom = "Angkatan"
        print("Format penulisan : 2026 --> 26")
        kata_kunci = input("Masukkan nilai Angkatan yang dicari : ").strip()

    elif kategori == "2":
        kolom = "Prodi"
        daftar_prodi = [
            "Rekayasa Perangkat Lunak",
            "Pendidikan Multimedia",
            "Pendidikan Guru Sekolah Dasar",
            "Pendidikan Guru Pendidikan Anak Usia Dini",
            "Teknik Komputer"
        ]

        print("""
Prodi Tersedia:
(1) Rekayasa Perangkat Lunak
(2) Pendidikan Multimedia
(3) Pendidikan Guru Sekolah Dasar
(4) Pendidikan Guru Pendidikan Anak Usia Dini
(5) Teknik Komputer
        """)

        pilihan_prodi = ""

        # Loop validasi terus berjalan selama input belum berupa angka 1 sampai 5
        while not pilihan_prodi.isdigit() or not (1 <= int(pilihan_prodi) <= len(daftar_prodi)):
            pilihan_prodi = input(f"Pilih Prodi (1 - {len(daftar_prodi)}): ").strip()

            if not pilihan_prodi.isdigit():
                print("Error: Masukkan nomor berupa angka!")
            elif not (1 <= int(pilihan_prodi) <= len(daftar_prodi)):
                print(f"Error: Pilihan harus antara 1 sampai {len(daftar_prodi)}!")

        kata_kunci = daftar_prodi[int(pilihan_prodi) - 1]

    hasil = [
        baris for baris in dataProfil
        if baris.get(kolom, "").strip().lower() == kata_kunci.lower()
    ]

    return hasil


def PencarianString():
    kata_kunci = input("Masukkan kata yang ingin dicari : ").strip().lower()

    if not kata_kunci:
        print("Kata pencarian tidak boleh kosong!")
        return []

    user_aktif = str(account.currentUser).strip()

    hasil = []
    # Loop memeriksa kecocokan string tanpa membocorkan kolom user_id maupun kontak yang belum berelasi
    for baris in dataProfil:
        id_profil = baris.get("User_ID", "").strip()
        sudah_relasi = profile.cek_status_relasi(user_aktif, id_profil) or (
            id_profil.lower() == user_aktif.lower()
        )

        cocok = False
        for kolom, nilai in baris.items():
            nama_kolom = kolom.strip().lower()
            if not nilai or nama_kolom == "user_id":
                continue
            if nama_kolom == "kontak" and not sudah_relasi:
                continue
            if kata_kunci in nilai.lower():
                cocok = True

        if cocok:
            hasil.append(baris)

    return hasil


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

    return int(pilihan) - 1


def KirimPesan(profil_tujuan):
    penerima = profil_tujuan.get("User_ID", "").strip()
    nama_penerima = (profil_tujuan.get("Nama") or profil_tujuan.get("NamaDisplay") or penerima).strip()
    pengirim_aktif = account.currentUser

    if not penerima:
        print("User_ID penerima tidak tersedia. Pesan tidak dapat dikirim.")
        input("Tekan Enter untuk melanjutkan...")
        return

    message = input(f"Masukkan pesan untuk {nama_penerima}:\n").strip()

    if not message:
        print("Pesan tidak boleh kosong!")
        input("Tekan Enter untuk melanjutkan...")
        return

    # Cek apakah akhir file sudah memiliki baris baru (\n) tanpa menggunakan .seek()
    if os.path.exists(csvInteraksi) and os.path.getsize(csvInteraksi) > 0:
        with open(csvInteraksi, mode="r", encoding="utf-8") as f_cek:
            isi_file = f_cek.read()
            if len(isi_file) > 0 and isi_file[-1] != "\n":
                with open(csvInteraksi, mode="a", encoding="utf-8") as f_enter:
                    f_enter.write("\n")

    # Membuat DataFrame berisi pesan tanpa kode pesan
    baris_baru = pd.DataFrame(
        [[penerima, pengirim_aktif, message]],
        columns=["Penerima", "Pengirim", "Pesan"]
    )

    # Menambahkan pesan ke file interaksi
    perlu_header = not os.path.exists(csvInteraksi) or os.path.getsize(csvInteraksi) == 0

    baris_baru.to_csv(
        csvInteraksi,
        mode="a",
        header=perlu_header,
        index=False,
        encoding="utf-8"
    )

    print(f"Pesan berhasil dikirim ke {nama_penerima} sebagai {pengirim_aktif}!")
    input("Tekan Enter untuk melanjutkan...")


def Pilihan_Interaksi(hasil, nomor_awal, nomor_akhir, ada_halaman_sebelumnya, ada_halaman_berikutnya):
    print("\nPilihan Opsi")
    print("(1) Interaksi & kirim pesan")

    opsi_valid = ["1"]

    if ada_halaman_berikutnya:
        print("(2) Lanjut (halaman berikutnya)")
        opsi_valid.append("2")

    if ada_halaman_sebelumnya:
        print("(3) Kembali (halaman sebelumnya)")
        opsi_valid.append("3")

    print("(99) Kembali ke menu pencarian\n")
    opsi_valid.append("99")

    daftar_opsi_teks = ", ".join(opsi_valid)
    pilihan = ""

    # Loop validasi terus berjalan selama input tidak sesuai opsi halaman yang tersedia
    while pilihan not in opsi_valid:
        pilihan = input("Masukkan Pilihan Anda : ").strip()

        if pilihan not in opsi_valid:
            print(f"Error: Input tidak valid! Pilih {daftar_opsi_teks}.")

    if pilihan == "1":
        indeks_tujuan = CheckFailure_PilihanProfil(nomor_awal, nomor_akhir)
        KirimPesan(hasil[indeks_tujuan])

    return pilihan


def TampilkanHasil(hasilPencarian):
    if hasilPencarian:
        total_hasil = len(hasilPencarian)
        batas_per_halaman = 5
        indeks_awal = 0
        selesai_lihat = False

        # Loop menampilkan hasil pencarian maksimal 5 profil per halaman hingga user kembali ke menu pencarian atau mengirim pesan
        while not selesai_lihat:
            clear_screen()
            tampilan_Pencarian()

            indeks_akhir = min(indeks_awal + batas_per_halaman, total_hasil)
            potongan_hasil = hasilPencarian[indeks_awal:indeks_akhir]

            user_aktif = str(account.currentUser).strip()

            print("\n===== HASIL PENCARIAN =====")
            print("Jumlah hasil ditemukan :", total_hasil)
            print(f"Menampilkan profil     : {indeks_awal + 1} - {indeks_akhir} dari {total_hasil}")

            # Loop menampilkan maksimal 5 profil pada halaman aktif dan mengecek status relasi via module.profile
            for nomor, baris in enumerate(potongan_hasil, start=indeks_awal + 1):
                id_profil = baris.get("User_ID", "").strip()
                nama = (baris.get("Nama") or baris.get("NamaDisplay") or "-").strip()
                angkatan = baris.get("Angkatan", "-").strip()
                prodi = baris.get("Prodi", "-").strip()
                biodata = baris.get("Biodata", "-").strip()

                sudah_relasi = profile.cek_status_relasi(user_aktif, id_profil) or (
                    id_profil.lower() == user_aktif.lower()
                )

                if sudah_relasi:
                    kontak = baris.get("Kontak", "-").strip()
                else:
                    kontak = "[Tersembunyi - Saling kirim pesan untuk melihat kontak]"

                print(f"\n===== PROFIL {nomor} =====")
                print(f"{'Nama':<10}: {nama}")
                print(f"{'Angkatan':<10}: {angkatan}")
                print(f"{'Prodi':<10}: {prodi}")
                print(f"{'Kontak':<10}: {kontak}")
                print()
                print(f"{'Biodata':<10}: {biodata}")

            ada_halaman_sebelumnya = indeks_awal > 0
            ada_halaman_berikutnya = indeks_akhir < total_hasil
            aksi = Pilihan_Interaksi(
                hasilPencarian,
                indeks_awal + 1,
                indeks_akhir,
                ada_halaman_sebelumnya,
                ada_halaman_berikutnya
            )

            if aksi == "2" and ada_halaman_berikutnya:
                indeks_awal += batas_per_halaman
            elif aksi == "3" and ada_halaman_sebelumnya:
                indeks_awal = max(0, indeks_awal - batas_per_halaman)
            else:
                selesai_lihat = True

    else:
        clear_screen()
        tampilan_Pencarian()
        print("\nData tidak ditemukan!")
        input("Tekan Enter untuk melanjutkan...")


def OpsiPencarian():
    global OpsiMenu, hasilPencarian

    pilihan = CheckFailure_OpsiPencarian()

    if pilihan == 1:
        hasilPencarian = PencarianKategori()
        TampilkanHasil(hasilPencarian)

    elif pilihan == 2:
        hasilPencarian = PencarianString()
        TampilkanHasil(hasilPencarian)

    elif pilihan == 99:
        OpsiMenu = 99


# fitur utama
def fitur_search():
    global OpsiMenu, dataProfil

    # validasi file CSV
    if not os.path.exists(csvProfil):
        print("File CSV profil tidak ditemukan!")
        return

    # membaca data profil dan membersihkan spasi pada header
    df_profil = pd.read_csv(csvProfil, dtype=str)
    df_profil.columns = df_profil.columns.str.strip()

    if len(df_profil.columns) == 0:
        print("File CSV tidak memiliki header!")
        return

    dataProfil = df_profil.fillna("").to_dict(orient="records")

    if not dataProfil:
        print("Data CSV masih kosong!")
        return

    OpsiMenu = 0

    # Loop pencarian sampai pengguna memilih 99
    while OpsiMenu != 99:
        clear_screen()
        tampilan_Pencarian()
        Pilihan_Pencarian()
        OpsiPencarian()


# Biar ga langsung jalan kalau pakai import
if __name__ == "__main__":
    fitur_search()