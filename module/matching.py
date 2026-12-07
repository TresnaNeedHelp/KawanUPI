import os
import random
import pandas as pd

csvProfil = "../data/KawanUPI_Profile.csv"
OpsiMenu = 3

dataframeMatch = pd.read_csv(csvProfil)
dataframeLength = len(dataframeMatch)

randomNumber = random.randint(0, dataframeLength - 1)
Nama, Angkatan, Prodi, Biodata, Kontak = dataframeMatch.iloc[randomNumber]

BisaKirimPesan = False

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def tampilan_PencarianAcak(Nama, Angkatan, Prodi, Kontak, Biodata):
    print(rf"""
    _   __                          _   _______ _____ 
    | | / /                         | | | | ___ \_   _|
    | |/ /  __ ___      ____ _ _ __ | | | | |_/ / | |  
    |    \ / _` \ \ /\ / / _` | '_ \| | | |  __/  | |  
    | |\  \ (_| |\ V  V / (_| | | | | |_| | |    _| |_ 
    \_| \_/\__,_| \_/\_/ \__,_|_| |_|\___/\_|    \___/ 
                                                    
    {Nama}
    ============================================
    Angkatan: {Angkatan}
    Prodi: {Prodi}
    Kontak: {Kontak}

    Biodata:
    {Biodata}

    """)

def Pilihan_PencarianAcak():
    print("""
    Pilihan Opsi
    (1) Interaksi & kirim pesan
    (2) Lewati
    (99) Kembali ke menu awal    
    """)

def OpsiMatch():
    global BisaKirimPesan, OpsiMenu
    OpsiMatch = int(input("Masukkan Pilihan Anda: "))    
    if OpsiMatch == 1:
        BisaKirimPesan = True
    elif OpsiMatch == 2:
        BisaKirimPesan = False
    elif OpsiMatch == 99:
        OpsiMenu = 99

def KirimPesan():
    global BisaKirimPesan
    if BisaKirimPesan == True:
        message = input("Masukkan Pesan anda: \n")
        BisaKirimPesan = False
        return message

def CheckFailure_OpsiMatch():
    OpsiMatch = int(input("Pilih salah satu: "))
    if OpsiMatch not in (1, 2, 99):
        print("tidak ada OpsiMatch tersebut")
    else:
        return OpsiMatch


#fitur utama
def match():
    global OpsiMenu, randomNumber, Nama, Angkatan, Prodi, Biodata, Kontak
    OpsiMenu = 0
    while OpsiMenu != 99:
        clear_screen()
        randomNumber = random.randint(0, dataframeLength - 1)
        Nama, Angkatan, Prodi, Biodata, Kontak = dataframeMatch.iloc[randomNumber]
        
        tampilan_PencarianAcak(Nama, Angkatan, Prodi, Kontak, Biodata)
        Pilihan_PencarianAcak()
        OpsiMatch()
        KirimPesan()
match()
