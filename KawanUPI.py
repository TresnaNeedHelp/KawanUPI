import os

# Import semua fitur dari folder module
import module.account as account
import module.matching as matching
import module.search as search
import module.notification as notification
import module.history as history
import module.profile as profile
import module.setting as setting


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def main_menu(id_user):
    pilihan = ""

    # Loop menu utama berjalan terus selama user belum memilih 99 (Log out / kembali ke menu awal)
    while pilihan != "99":
        clear_screen()
        print(rf"""
            ___  ___  ___  _____ _   _  ___  ___ _____ _   _ _   _ 
            |  \/  | / _ \|_   _| \ | | |  \/  ||  ___| \ | | | | |
            | .  . |/ /_\ \ | | |  \| | | .  . || |__ |  \| | | | |
            | |\/| ||  _  | | | | . ` | | |\/| ||  __|| . ` | | | |
            | |  | || | | |_| |_| |\  | | |  | || |___| |\  | |_| |
            \_|  |_/\_| |_/\___/\_| \_/ \_|  |_/\____/\_| \_/\___/ 

            Akun Aktif: {id_user}
        """)

        print("1. Match (For You)")
        print("2. Find")
        print("3. Notification")
        print("4. History")
        print("5. My Profile")
        print("6. Setting")
        print("99. Log Out")

        pilihan = input("\nSelect a menu : ").strip()

        if pilihan == "1":
            matching.currentPengirim = id_user
            matching.fitur_match()

        elif pilihan == "2":
            search.currentUser = id_user
            search.fitur_search()

        elif pilihan == "3":
            notification.currentAccount = id_user
            notification.fitur_notification()

        elif pilihan == "4":
            history.currentAccount = id_user
            history.fitur_history()

        elif pilihan == "5":
            profile.fitur_profile()

        elif pilihan == "6":
            setting.currentUser = id_user
            setting.fitur_setting()

        elif pilihan == "99":
            print("Berhasil log out...")

        else:
            print("Input tidak valid! Silakan pilih menu yang tersedia.")
            input("Tekan Enter untuk melanjutkan...")


def start_app():
    select = ""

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

                        FIND YOUR PARTNER                                          
        """)
        print("1. Login")
        print("2. Register")
        print("3. Exit")

        select = input("\nSelect a menu : ").strip()

        if select == "1":
            id_user = account.fitur_login()
            if id_user is not None:
                main_menu(id_user)

        elif select == "2":
            id_user = account.fitur_register()
            if id_user is not None:
                main_menu(id_user)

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
    start_app()