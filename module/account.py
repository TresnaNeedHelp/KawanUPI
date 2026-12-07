import pandas as pd

file_account = "data/KawanUPI_Account.csv"

def register():
    data_account = pd.read_csv(file_account)

    print(r"""

    ______ _____ _____ _____ _____ _____ ___________ 
    | ___ \  ___|  __ \_   _/  ___|_   _|  ___| ___ \
    | |_/ / |__ | |  \/ | | \ `--.  | | | |__ | |_/ /
    |    /|  __|| | __  | |  `--. \ | | |  __||    / 
    | |\ \| |___| |_\ \_| |_/\__/ / | | | |___| |\ \ 
    \_| \_\____/ \____/\___/\____/  \_/ \____/\_| \_|
                                                    
                                                    
    """)
    username        = input("Username         : ")
    password        = input("Password         : ")
    confirmPassword = input("Confirm Password : ")

    if username == "" or password == "":
        print("\nRequired to fill username and password")
        return

    if username in data_account["username"].values:
        print("\nUsername has been used")
        return

    if password != confirmPassword:
        print("\nConfirm password does not match!")
        return

    # Bikin id_user
    id_user = "U" + str(len(data_account) + 1).zfill(3)

    new_account = pd.DataFrame({
        "id_user": [id_user],
        "username": [username],
        "password": [password]
    })

    data_account = pd.concat(
        [data_account, new_account],
        ignore_index=True
    )

    data_account.to_csv(file_account, index=False)

    print("\nRegister succesfull!")
    print("Please Login")



def login():

    data_account = pd.read_csv(file_account)

    print(r"""
     _     _____ _____ _____ _   _ 
    | |   |  _  |  __ \_   _| \ | |
    | |   | | | | |  \/ | | |  \| |
    | |   | | | | | __  | | | . ` |
    | |___\ \_/ / |_\ \_| |_| |\  |
    \_____/\___/ \____/\___/\_| \_/
                               
                                                                                                                                           
    """)

    username = input("Username : ")
    password = input("Password : ")

    # Mengecek akun
    account = data_account[
        (data_account["username"] == username) &
        (data_account["password"] == password)
    ]

    if len(account) > 0:

        id_user = account["id_user"].values[0]

        print("\nLogin succesfull!")
        print("Welcome!,", username)

        return id_user

    else:

        print("\nIncorrect Username or password!")