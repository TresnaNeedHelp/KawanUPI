import os
import pandas as pd
import pwinput # library buat nutup password jadi *

# keperluan akses csv
file_account = "./data/KawanUPI_Account.csv"
file_session = "./data/session.txt"
# untuk set akun saat ini
currentUser = ""

# bersihin layar
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# tampilan register
def tampilan_register():
    print(r"""
 _  __                     _   _ ___ ___ 
| |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
| ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
|_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
    | _ \___ __ _(_)__| |_ ___ _ _           
    |   / -_) _` | (_-<  _/ -_) '_|          
    |_|_\___\__, |_/__/\__\___|_|            
            |___/                            
============================================
Catatan:
- Username akan otomatis disimpan dalam huruf kecil.
- Password bersifat case-sensitive (huruf besar/kecil berpengaruh).
- Jangan konfirmasi kata sandi jika ingin ke menu awal
============================================
    """)

# tampilian login
def tampilan_login():
    print(r"""
 _  __                     _   _ ___ ___ 
| |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
| ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
|_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
        | |   ___  __ _(_)_ _             
        | |__/ _ \/ _` | | ' \          
        |____\___/\__, |_|_||_|                  
                  |___/                  
    """)

def simpan_session(username):
    with open(file_session, mode="w", encoding="utf-8") as f:
        f.write(username.strip())

def hapus_session():
    global currentUser
    currentUser = ""
    with open(file_session, mode="w", encoding="utf-8") as f:
        f.write("")

def cek_session():
    global currentUser
    if not os.path.exists(file_session) or os.path.getsize(file_session) == 0:
        return None

    with open(file_session, mode="r", encoding="utf-8") as f:
        saved_user = f.read().strip()

    if saved_user == "":
        return None

    # Pastikan username yang tersimpan di session masih valid di KawanUPI_Account.csv
    if os.path.exists(file_account) and os.path.getsize(file_account) > 0:
        data_account = pd.read_csv(file_account, dtype=str).fillna("")
        data_account.columns = data_account.columns.str.strip()
        if saved_user in data_account["username"].str.strip().values:
            currentUser = saved_user
            return currentUser

    return None

def tanya_ulang():
    """Return True kalau user mengetik 99 (ingin kembali ke menu awal)."""
    pilihan = input("Tekan Enter untuk coba lagi atau ketik 99 untuk ke menu awal : ").strip()
    return pilihan == "99"

def fitur_register():

    data_account = pd.read_csv(file_account, dtype=str)
    data_account.columns = data_account.columns.str.strip()

    register_berhasil = False

    # Loop registrasi terus berjalan hingga user berhasil mendaftarkan akun yang valid
    while not register_berhasil:
        clear_screen()
        tampilan_register()

        username = input("Masukkan Nama Akun Anda : ").strip().lower()
        password = pwinput.pwinput("Masukkan Kata Sandi     : ", mask="*").strip()
        confirmPassword = pwinput.pwinput("Konfirmasi Kata Sandi   : ", mask="*").strip()

        pesan_error = None

        if username == "" or password == "":
            pesan_error = "Anda harus mengisi username dan kata sandi!"
        elif username in data_account["username"].str.strip().str.lower().values:
            pesan_error = "Nama Akun Sudah Terpakai!"
        elif len(password) < 8:
            pesan_error = "Kata Sandi minimal 8 karakter!"
        elif password != confirmPassword:
            pesan_error = "Konfirmasi Kata Sandi Tidak Cocok!"
        else:
            register_berhasil = True

        if pesan_error:
            print("\n" + pesan_error)
            if tanya_ulang():
                return None  # kembali ke menu awal

    # Cek apakah akhir file sudah memiliki baris baru (\n) tanpa menggunakan .seek()
    if os.path.exists(file_account) and os.path.getsize(file_account) > 0:
        with open(file_account, mode="r", encoding="utf-8") as f_cek:
            isi_file = f_cek.read()
            if len(isi_file) > 0 and isi_file[-1] != "\n":
                with open(file_account, mode="a", encoding="utf-8") as f_enter:
                    f_enter.write("\n")

    # Tambahkan 1 baris data baru dengan format: username,password
    new_account = pd.DataFrame([[username, password]])
    new_account.to_csv(file_account, mode="a", header=False, index=False, encoding="utf-8")

    print(f"\nRegister successful! Username terdaftar sebagai '{username}'.")
    print("Mohon masukkan akun...")
    input("Tekan Enter untuk melanjutkan ke halaman Masuk...")

    # Alihkan user langsung ke fitur login setelah register berhasil
    return fitur_login()

# fitur login
def fitur_login():
    #ngambil user saat ini
    global currentUser

    data_account = pd.read_csv(file_account, dtype=str)
    data_account.columns = data_account.columns.str.strip()

    login_berhasil = False

    # Loop login terus berjalan hingga username dan password sesuai dengan data di CSV
    while not login_berhasil:
        clear_screen()
        tampilan_login()

        username = input("Username : ").strip().lower()
        password = pwinput.pwinput("Password : ", mask="*").strip()

        # Mengecek kecocokan username (username diubah ke huruf kecil dulu) dan password di CSV
        account = data_account[
            (data_account["username"].str.strip().str.lower() == username) &
            (data_account["password"].str.strip() == password)
        ]

        if len(account) > 0:
            currentUser = username
            simpan_session(username)
            login_berhasil = True
            print("\nLogin successful!")
            print(f"Welcome, {currentUser}!")
            input("Tekan Enter untuk masuk ke menu utama...")
        else:
            print("\nIncorrect Username or password! Please try again.")
            if tanya_ulang():
                return None  # kembali ke menu awal

    return currentUser