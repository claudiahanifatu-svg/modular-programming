import os

from segi_lima.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segi Lima")
        print("------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            os.system("cls")
            break
        else:
            keliling: float = float(input("Masukkan nilai keliling: "))
            apotema: float = float(input("Masukkan nilai apotema: "))
            panjang_sisi: float = float(input("masukkan nilai panjang sisi"))

            match pilihan:
                case 1:
                    print(f"keliling = {hitung_keliling(panjang_sisi)}")
                case 2:
                    print(f"luas = {hitung_luas(keliling, apotema)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")