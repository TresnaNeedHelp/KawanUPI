import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def tampilan_awal():
    print(rf"""
        
     _   __                          _   _______ _____ 
    | | / /                         | | | | ___ \_   _|
    | |/ /  __ ___      ____ _ _ __ | | | | |_/ / | |  
    |    \ / _` \ \ /\ / / _` | '_ \| | | |  __/  | |  
    | |\  \ (_| |\ V  V / (_| | | | | |_| | |    _| |_ 
    \_| \_/\__,_| \_/\_/ \__,_|_| |_|\___/\_|    \___/ 
    
    (Muncul status salah input jika terjadi input tidak valid)
    Pilih Opsi untuk melanjutkan:
    (1) Masuk
    (2) Daftar
    (3) Keluar dari aplikasi
    """)

def tampilan_masuk():
    print(rf"""
     _  __                     _   _ ___ ___ 
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
            | |   ___  __ _(_)_ _                    
            | |__/ _ \/ _` | | ' \                   
            |____\___/\__, |_|_||_|                  
                      |___/                          

                                          
    (Muncul status salah input jika terjadi input tidak valid)    
    Masukkan User_ID Anda       :
    Masukkan Kata Sandi Anda    :
    """)

def tampilan_daftar():
    print(rf"""
     _  __                     _   _ ___ ___ 
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
        | _ \___ __ _(_)__| |_ ___ _ _           
        |   / -_) _` | (_-<  _/ -_) '_|          
        |_|_\___\__, |_/__/\__\___|_|            
                |___/                            

                
    (Muncul status salah input jika terjadi input tidak valid)                
    Buat User_ID Anda       :
    Buat Kata Sandi Anda    :    
    """)

def tampilan_menu():
    print(rf"""
     _   __                          _   _______ _____ 
    | | / /                         | | | | ___ \_   _|
    | |/ /  __ ___      ____ _ _ __ | | | | |_/ / | |  
    |    \ / _` \ \ /\ / / _` | '_ \| | | |  __/  | |  
    | |\  \ (_| |\ V  V / (_| | | | | |_| | |    _| |_ 
    \_| \_/\__,_| \_/\_/ \__,_|_| |_|\___/\_|    \___/ 

    



    (Muncul status salah input jika terjadi input tidak valid)    
    Selamat Datang!

    Pilih Opsi:
    (1) Pencarian Acak      [Match]
    (2) Pencarian Spesifik  [Find]
    (3) Notifikasi          [Notification]
    (4) Profil Anda         [Profile]
    (5) Keluar Aplikasi   

    """)
def tampilan_match():
    print(rf"""
     _  __                     _   _ ___ ___ 
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
            __  __      _      _                    
            |  \/  |__ _| |_ __| |_                  
            | |\/| / _` |  _/ _| ' \                 
            |_|  |_\__,_|\__\__|_||_|                
                                            
                                                    
    [nama]
    ===================================================
    Angkatan: [Angkatan]
    Prodi: [Prodi]
    Kontak: [Kontak]

    Biodata:
    [Biodata] 

    
    ===================================================
    (Muncul status salah input jika terjadi input tidak valid)
    Pilihan Opsi
    (1) Interaksi & kirim pesan
    (2) Lewati
    (99) Kembali ke menu awal    
    """)

def tampilan_find():
    print(rf"""
     _  __                     _   _ ___ ___ 
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
            / __| ___ __ _ _ _ __| |_            
            \__ \/ -_) _` | '_/ _| ' \           
            |___/\___\__,_|_| \__|_||_|          
                                            
    (Muncul status salah input jika terjadi input tidak valid)
    Ketik pencarian anda    :
    
    """)

def tampilan_find_ketemu():
    print(rf"""
     _  __                     _   _ ___ ___ 
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
            / __| ___ __ _ _ _ __| |_            
            \__ \/ -_) _` | '_/ _| ' \           
            |___/\___\__,_|_| \__|_||_|          

    Menampilkan profil dengan filter pencarian:

    [nama]
    ===================================================
    Angkatan: [Angkatan]
    Prodi: [Prodi]
    Kontak: [Kontak]

    Biodata:
    [Biodata] 

    
    ===================================================
    (Muncul status salah input jika terjadi input tidak valid)
    Pilihan Opsi
    (1) Interaksi & kirim pesan
    (2) Lewati
    (99) Kembali ke menu awal

    """)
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
                                            
                                        
    Notifikasi Anda:

    [Nama]
    Pesan:
    "Haloooo, ayo berteman!"

    [Nama]
    Pesan:
    "Haloooo, ayo berteman!"

    [Nama]
    Pesan:
    "Haloooo, ayo berteman!"

    [Nama]
    Pesan:
    "Haloooo, ayo berteman!"

    (Muncul status salah input jika terjadi input tidak valid)
    Pilihan Opsi
    (1) Interaksi & kirim pesan
    (2) Lewati
    (99) Kembali ke menu awal
    """)

def tampilan_profile():
    print(rf"""
     _  __                     _   _ ___ ___ 
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
            ___          __ _ _              
            | _ \_ _ ___ / _(_) |___          
            |  _/ '_/ _ \  _| | / -_)         
            |_| |_| \___/_| |_|_\___|         
                                          
    

    [nama]
    ===================================================
    Angkatan: [Angkatan]
    Prodi: [Prodi]
    Kontak: [Kontak]

    Biodata:
    [Biodata] 

    
    ===================================================
    (Muncul status salah input jika terjadi input tidak valid)
    Pilihan Opsi
    (1) Perbarui Profil
    (99) Kembali ke menu awal

    """)

def tampilan_setting():
    print(rf"""
     _  __                     _   _ ___ ___ 
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
         ___      _   _   _                 
        / __| ___| |_| |_(_)_ _  __ _       
        \__ \/ -_)  _|  _| | ' \/ _` |      
        |___/\___|\__|\__|_|_||_\__, |      
                                |___/       


    (Muncul status salah input jika terjadi input tidak valid)
    Pilih Opsi
    (1) tampilkan detail akun
    (2) keluar aplikasi
    (99) kembali ke menu
    """)

def tampilan_daftarRelasi():
    print(rf"""
     _  __                     _   _ ___ ___ 
    | |/ /__ ___ __ ____ _ _ _| | | | _ \_ _|
    | ' </ _` \ V  V / _` | ' \ |_| |  _/| | 
    |_|\_\__,_|\_/\_/\__,_|_||_\___/|_| |___|
     ___     _      _   _                    
    | _ \___| |__ _| |_(_)___ _ _  ___       
    |   / -_) / _` |  _| / _ \ ' \(_-<       
    |_|_\___|_\__,_|\__|_\___/_||_/__/       
                                            

    Daftar Relasi Anda:

    [Nama][Angkatan][Prodi]
    
    [Nama][Angkatan][Prodi]

    [Nama][Angkatan][Prodi]

    [Nama][Angkatan][Prodi]
    
    [Nama][Angkatan][Prodi]

    (Muncul status salah input jika terjadi input tidak valid)
    Pilih Opsi
    (1) Kembali ke Profile
    """)





def pilihan_TUI():
    while True:
        print("""
    ===================================================
            INI ADALAH INPUT UNTUK GANTI TAMPILAN

    Pilih tampilan yang ingin dilihat:
    (1)  Tampilan Awal
    (2)  Tampilan Masuk
    (3)  Tampilan Daftar
    (4)  Tampilan Menu
    (5)  Tampilan Match
    (6)  Tampilan Find
    (7)  Tampilan Find Ketemu
    (8)  Tampilan Notification
    (9)  Tampilan Profile
    (10) Tampilan Setting
    (11) Tampilan Daftar Relasi
    (0)  Keluar
    ===================================================
        """)
        
        pilihan = input("Pilih nomor tampilan: ")

        if pilihan == "1":
            clear_screen()
            tampilan_awal()
        elif pilihan == "2":
            clear_screen()
            tampilan_masuk()
        elif pilihan == "3":
            clear_screen()
            tampilan_daftar()
        elif pilihan == "4":
            clear_screen()
            tampilan_menu()
        elif pilihan == "5":
            clear_screen()
            tampilan_match()
        elif pilihan == "6":
            clear_screen()
            tampilan_find()
        elif pilihan == "7":
            clear_screen()
            tampilan_find_ketemu()
        elif pilihan == "8":
            clear_screen()
            tampilan_notification()
        elif pilihan == "9":
            clear_screen()
            tampilan_profile()
        elif pilihan == "10":
            clear_screen()
            tampilan_setting()
        elif pilihan == "11":
            clear_screen()
            tampilan_daftarRelasi()
        elif pilihan == "0":
            print("Keluar dari preview TUI.")
            break
        else:
            clear_screen()
            print("Input tidak valid! Silakan pilih angka yang tersedia.")

# tampilan awal untuk melihat tui konsep
print(rf"""

  _  __                         _    _ _____ _____               
 | |/ /                        | |  | |  __ \_   _|              
 | ' / __ ___      ____ _ _ __ | |  | | |__) || |                
 |  < / _` \ \ /\ / / _` | '_ \| |  | |  ___/ | |                
 | . \ (_| |\ V  V / (_| | | | | |__| | |    _| |_               
 |_|\_\__,_| \_/\_/_\__,_|_| |_|\____/|_|   |_____|          _   
 |__   __| |  | |_   _|     / ____|                         | |  
    | |  | |  | | | |______| |     ___  _ __   ___ ___ _ __ | |_ 
    | |  | |  | | | |______| |    / _ \| '_ \ / __/ _ \ '_ \| __|
    | |  | |__| |_| |_     | |___| (_) | | | | (_|  __/ |_) | |_ 
    |_|   \____/|_____|     \_____\___/|_| |_|\___\___| .__/ \__|
                                                      | |        
                                                      |_|        
    """)

pilihan_TUI()