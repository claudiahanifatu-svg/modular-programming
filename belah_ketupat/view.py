import os

from belah_ketupat.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Belah Ketupat")
        print("------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            os.system("cls")
            break
        else:
            diagonal_1: float = float(input("Masukkan nilai diagonal_1: "))
            diagonal_2: float = float(input("Masukkan nilai diagonal_2: "))
            sisi: float = float(input("masukkan nilai sisi: "))

            match pilihan:
                case 1:
                    print(f"keliling = {hitung_keliling(sisi)}")
                case 2:
                    print(f"luas = {hitung_luas(diagonal_1, diagonal_2)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")