import os
from datetime import datetime 
import pandas as pd
import module.account as account
import module.profile as profile

# --- KONFIGURASI PATH & VARIABEL GLOBAL ---
# Mengambil lokasi folder utama proyek (satu tingkat di atas folder module)

# Keperluan akses csv
csvProfil = "./data/KawanUPI_Profile.csv"
csvInteraksi = "./data/KawanUPI_Interaction.csv"

# List global untuk menampung seluruh data profil yang dimuat dari CSV
dataProfil = []

# Variabel global untuk melacak status menu dan menampung hasil pencarian
OpsiMenu = 0
hasilPencarian = []


# --- FUNGSI TAMPILAN & UTILITAS ---
def clear_screen():
    # Membersihkan layar terminal sesuai sistem operasi (Windows menggunakan 'cls', Linux/Mac menggunakan 'clear')
    os.system('cls' if os.name == 'nt' else 'clear')


def tampilan_Find():
    # Menampilkan header ASCII art untuk fitur Find
    print(rf"""
 _  __                     _   _ ___ ___ 
| |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
| ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
|_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
            ___ _         _              
           | __(_)_ _  __| |             
           | _|| | ' \/ _` |             
           |_| |_|_||_\__,_|             

=========================================
    """)


def Pilihan_Find():
    # Menampilkan daftar opsi utama pada menu pencarian
    print("""
Pilihan Opsi
(1) Pencarian berdasarkan kategori
(2) Pencarian berdasarkan string
(99) Kembali ke menu awal
    """)


# --- FUNGSI VALIDASI INPUT ---
def CheckFailure_OpsiFind():
    pilihan = ""

    # Loop validasi terus berjalan selama input bukan 1, 2, atau 99
    while pilihan not in ("1", "2", "99"):
        pilihan = input("Masukkan Pilihan Anda : ").strip()

        if pilihan not in ("1", "2", "99"):
            print("Error: Input tidak valid! Pilih 1, 2, atau 99.")

    # Mengembalikan pilihan yang sudah divalidasi dalam bentuk integer
    return int(pilihan)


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


# --- FUNGSI LOGIKA PENCARIAN ---
def PencarianKategori():
    # Menampilkan sub-menu pilihan kategori pencarian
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

    # Pengaturan filter jika user memilih kategori Angkatan
    if kategori == "1":
        kolom = "Angkatan"
        print("Format penulisan : 2026 --> 26")
        kata_kunci = input("Masukkan nilai Angkatan yang dicari : ").strip()

    # Pengaturan filter jika user memilih kategori Program Studi (Prodi)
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

        # Mengambil nama prodi berdasarkan nomor pilihan user
        kata_kunci = daftar_prodi[int(pilihan_prodi) - 1]

    # Menyaring baris dataProfil yang nilai kolomnya sama persis dengan kata_kunci (case-insensitive)
    hasil = [
        baris for baris in dataProfil
        if baris.get(kolom, "").strip().lower() == kata_kunci.lower()
    ]

    return hasil


def PencarianString():
    # Meminta input kata kunci bebas dan mengubahnya ke huruf kecil untuk pencarian case-insensitive
    kata_kunci = input("Masukkan kata yang ingin dicari : ").strip().lower()

    # Mencegah pencarian jika input kosong
    if not kata_kunci:
        print("Kata pencarian tidak boleh kosong!")
        return []

    user_aktif = str(account.currentUser).strip()
    hasil = []

    # Loop memeriksa kecocokan string tanpa membocorkan kolom user_id maupun kontak yang belum berelasi
    for baris in dataProfil:
        id_profil = baris.get("User_ID", "").strip()
        
        # Mengecek apakah user aktif sudah berelasi dengan profil ini atau merupakan profil miliknya sendiri
        sudah_relasi = profile.cek_status_relasi(user_aktif, id_profil) or (
            id_profil.lower() == user_aktif.lower()
        )

        cocok = False
        # Memeriksa setiap kolom dan nilainya pada satu baris profil
        for kolom, nilai in baris.items():
            nama_kolom = kolom.strip().lower()
            
            # Lewati kolom kosong dan kolom user_id demi privasi ID
            if not nilai or nama_kolom == "user_id":
                continue
                
            # Lewati kolom kontak jika kedua pengguna belum saling berelasi
            if nama_kolom == "kontak" and not sudah_relasi:
                continue
                
            # Tandai cocok jika kata kunci ditemukan sebagai substring di dalam nilai kolom
            if kata_kunci in nilai.lower():
                cocok = True

        # Tambahkan profil ke daftar hasil jika ditemukan minimal satu kecocokan
        if cocok:
            hasil.append(baris)

    return hasil


# --- FUNGSI INTERAKSI & PENGIRIMAN PESAN ---
def KirimPesan(profil_tujuan):
    # Mengambil identitas penerima dan pengirim saat ini
    penerima = profil_tujuan.get("User_ID", "").strip()
    nama_penerima = (profil_tujuan.get("Nama") or profil_tujuan.get("NamaDisplay") or penerima).strip()
    pengirim_aktif = account.currentUser

    # Validasi ketersediaan User_ID penerima
    if not penerima:
        print("User_ID penerima tidak tersedia. Pesan tidak dapat dikirim.")
        input("Tekan Enter untuk melanjutkan...")
        return

    # Meminta isi pesan dari pengguna
    message = input(f"Masukkan pesan untuk {nama_penerima}:\n").strip()

    # Validasi agar pesan kosong tidak terkirim
    if not message:
        print("Pesan tidak boleh kosong!")
        input("Tekan Enter untuk melanjutkan...")
        return

    # [BARU] Mengambil tanggal & jam saat pesan dikirim
    waktu_sekarang = datetime.now().strftime("%d-%m-%Y %H:%M")

    # Cek apakah akhir file sudah memiliki baris baru (\n) agar baris baru CSV tidak menempel di baris terakhir
    if os.path.exists(csvInteraksi) and os.path.getsize(csvInteraksi) > 0:
        with open(csvInteraksi, mode="r", encoding="utf-8") as f_cek:
            isi_file = f_cek.read()
            if len(isi_file) > 0 and isi_file[-1] != "\n":
                with open(csvInteraksi, mode="a", encoding="utf-8") as f_enter:
                    f_enter.write("\n")

    # [BARU] Membuat DataFrame 1 baris berisi data pesan + kolom Waktu
    baris_baru = pd.DataFrame(
        [[penerima, pengirim_aktif, message, waktu_sekarang]],
        columns=["Penerima", "Pengirim", "Pesan", "Waktu"]
    )

    # Menentukan apakah header perlu ditulis (hanya jika file baru dibuat atau masih kosong)
    perlu_header = not os.path.exists(csvInteraksi) or os.path.getsize(csvInteraksi) == 0

    # Menyimpan (append) pesan baru ke file CSV interaksi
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
    # Menampilkan opsi aksi yang tersedia pada halaman hasil pencarian
    print("\nPilihan Opsi")
    print("(1) Interaksi & kirim pesan")

    opsi_valid = ["1"]

    # Opsi navigasi halaman berikutnya hanya muncul jika masih ada data di halaman selanjutnya
    if ada_halaman_berikutnya:
        print("(2) Lanjut (halaman berikutnya)")
        opsi_valid.append("2")

    # Opsi navigasi halaman sebelumnya hanya muncul jika bukan berada di halaman pertama
    if ada_halaman_sebelumnya:
        print("(3) Kembali (halaman sebelumnya)")
        opsi_valid.append("3")

    print("(99) Kembali ke menu Find\n")
    opsi_valid.append("99")

    daftar_opsi_teks = ", ".join(opsi_valid)
    pilihan = ""

    # Loop validasi terus berjalan selama input tidak sesuai opsi halaman yang tersedia
    while pilihan not in opsi_valid:
        pilihan = input("Masukkan Pilihan Anda : ").strip()

        if pilihan not in opsi_valid:
            print(f"Error: Input tidak valid! Pilih {daftar_opsi_teks}.")

    # Jika user memilih kirim pesan, minta nomor profil tujuan dan jalankan fungsi KirimPesan
    if pilihan == "1":
        indeks_tujuan = CheckFailure_PilihanProfil(nomor_awal, nomor_akhir)
        KirimPesan(hasil[indeks_tujuan])

    return pilihan


# --- FUNGSI PENAMPILAN HASIL (PAGINATION) ---
def TampilkanHasil(hasilPencarian):
    if hasilPencarian:
        total_hasil = len(hasilPencarian)
        batas_per_halaman = 5
        indeks_awal = 0
        selesai_lihat = False

        # Loop menampilkan hasil pencarian maksimal 5 profil per halaman hingga user kembali ke menu Find atau mengirim pesan
        while not selesai_lihat:
            clear_screen()
            tampilan_Find()

            # Menentukan batas akhir indeks potongan data untuk halaman saat ini
            indeks_akhir = min(indeks_awal + batas_per_halaman, total_hasil)
            potongan_hasil = hasilPencarian[indeks_awal:indeks_akhir]

            user_aktif = str(account.currentUser).strip()
            print("\n============ HASIL PENCARIAN ============")
            print("Jumlah hasil ditemukan :", total_hasil)
            print(f"Menampilkan profil     : {indeks_awal + 1} - {indeks_akhir} dari {total_hasil}")

            # Loop menampilkan maksimal 5 profil pada halaman aktif dan mengecek status relasi via module.profile
            for nomor, baris in enumerate(potongan_hasil, start=indeks_awal + 1):
                id_profil = baris.get("User_ID", "").strip()
                nama = (baris.get("Nama") or baris.get("NamaDisplay") or "-").strip()
                angkatan = baris.get("Angkatan", "-").strip()
                prodi = baris.get("Prodi", "-").strip()
                biodata = baris.get("Biodata", "-").strip()

                # Mengecek hak akses untuk melihat informasi kontak
                sudah_relasi = profile.cek_status_relasi(user_aktif, id_profil) or (
                    id_profil.lower() == user_aktif.lower()
                )

                if sudah_relasi:
                    kontak = baris.get("Kontak", "-").strip()
                else:
                    kontak = "[Tersembunyi - Saling kirim pesan untuk melihat kontak]"

                # Mencetak detail informasi profil yang diformat rapi
                print(f"\n===== PROFIL {nomor} =====")
                print(f"{'Nama':<10}: {nama}")
                print(f"{'Angkatan':<10}: {angkatan}")
                print(f"{'Prodi':<10}: {prodi}")
                print(f"{'Kontak':<10}: {kontak}")
                print()
                print(f"{'Biodata':<10}: {biodata}")

            # Menentukan ketersediaan tombol navigasi halaman
            ada_halaman_sebelumnya = indeks_awal > 0
            ada_halaman_berikutnya = indeks_akhir < total_hasil
            
            # Meminta aksi user di halaman saat ini
            aksi = Pilihan_Interaksi(
                hasilPencarian,
                indeks_awal + 1,
                indeks_akhir,
                ada_halaman_sebelumnya,
                ada_halaman_berikutnya
            )

            # Mengatur perpindahan halaman atau keluar dari tampilan hasil
            if aksi == "2" and ada_halaman_berikutnya:
                indeks_awal += batas_per_halaman
            elif aksi == "3" and ada_halaman_sebelumnya:
                indeks_awal = max(0, indeks_awal - batas_per_halaman)
            else:
                selesai_lihat = True

    else:
        # Tampilan jika tidak ada data yang cocok dengan kriteria pencarian
        clear_screen()
        tampilan_Find()
        print("\nData tidak ditemukan!")
        input("Tekan Enter untuk melanjutkan...")


# --- PENGONTROL MENU & ENTRY POINT ---
def OpsiFind():
    global OpsiMenu, hasilPencarian

    # Mengambil pilihan menu yang valid dari user
    pilihan = CheckFailure_OpsiFind()

    if pilihan == 1:
        # Menjalankan pencarian berdasarkan kategori lalu menampilkan hasilnya
        hasilPencarian = PencarianKategori()
        TampilkanHasil(hasilPencarian)

    elif pilihan == 2:
        # Menjalankan pencarian berdasarkan kata kunci string lalu menampilkan hasilnya
        hasilPencarian = PencarianString()
        TampilkanHasil(hasilPencarian)

    elif pilihan == 99:
        # Mengubah status OpsiMenu untuk menghentikan loop menu Find
        OpsiMenu = 99


def fitur_find():
    global OpsiMenu, dataProfil

    # Validasi keberadaan file CSV profil sebelum memulai fitur
    if not os.path.exists(csvProfil):
        print("File CSV profil tidak ditemukan!")
        return

    # Membaca seluruh data profil sebagai string dan membersihkan spasi berlebih pada nama kolom
    df_profil = pd.read_csv(csvProfil, dtype=str)
    df_profil.columns = df_profil.columns.str.strip()

    # Validasi struktur header CSV
    if len(df_profil.columns) == 0:
        print("File CSV tidak memiliki header!")
        return

    # Mengonversi DataFrame menjadi list of dictionaries dan mengisi nilai kosong (NaN) dengan string kosong
    dataProfil = df_profil.fillna("").to_dict(orient="records")

    # Validasi apakah file CSV memiliki isi data
    if not dataProfil:
        print("Data CSV masih kosong!")
        return

    # Mereset status menu setiap kali fitur_find dipanggil
    OpsiMenu = 0

    # Loop utama fitur pencarian sampai pengguna memilih 99 untuk keluar
    while OpsiMenu != 99:
        clear_screen()
        tampilan_Find()
        Pilihan_Find()
        OpsiFind()


# Memastikan fitur_find() hanya berjalan otomatis jika file ini dieksekusi langsung (bukan di-import)
if __name__ == "__main__":
    fitur_find()