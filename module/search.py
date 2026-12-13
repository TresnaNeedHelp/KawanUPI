import csv
import random
from pathlib import Path

def search():
    lokasi = Path(__file__).resolve().parent.parent
    file_csv = lokasi / "data" / "KawanUPI_Account.csv"

    # Validasi file
    if not file_csv.exists():
        print("File CSV tidak ditemukan!")
        return

    try:
        with open(file_csv, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            # Validasi header
            if not reader.fieldnames:
                print("File CSV tidak memiliki header!")
                return

            data = list(reader)

            # Validasi data
            if not data:
                print("Data CSV masih kosong!")
                return

            # Mengambil data secara acak
            hasil = random.choice(data)

            print("\n===== HASIL PENCARIAN =====")
            for kolom, nilai in hasil.items():
                print(f"{kolom} : {nilai}")

    except PermissionError:
        print("File CSV tidak dapat diakses!")
    except UnicodeDecodeError:
        print("Format encoding file CSV tidak sesuai!")
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")


if __name__ == "__main__":
    search()
