#Hanya tampilan

def tampilan_awal():
    print
    ("""
    KawanUPI

    Pilih Opsi
    (1) Masuk
    (2) Daftar
    (3) Keluar dari Aplikasi
    """)

def tampilan_masuk():
    print
    ("""
    KawanUPI

    Masukkan User_ID:
    Masukkan Kata Sandi:
    
    """)

def tampilan_Menu():
    print
    ("""

    Selamat Datang di KawanUPI!

    Pilih opsi
    (1) Pencarian Acak
    (2) Pencarian Spesifik
    (3) Lihat Profil Pribadi
    (4) Keluar dari Aplikasi
    """)

def tampilan_PencarianSpesifik():
    print
    ("""
    Ketik hal yang ingin anda cari pada biodata seseorang: (disini input buat pencarian)
    """)

    print
    ("""
    Terdapat (total profil) profil dengan pencarian anda
    (1) Tampilkan
    (2) Keluar dari Pencarian Spesifik
    """)

def tampilan_ProfilPribadi(nama, angkatan, prodi, biodata):
    print
    (f"""
    {nama}
    --------------------------------
    angkatan: {angkatan}
    prodi: {prodi}

    biodata:
    {biodata}






    Pilih Opsi:
    (1) Edit Nama Display, Angkatan & Prodi
    (2) Edit Biodata
    (3) Kembali
    """)