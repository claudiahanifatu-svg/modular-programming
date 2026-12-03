import os

from jajar_genjang.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Jajar Genjang")
        print("------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            os.system("cls")
            break
        else:
            alas: float = float(input("Masukkan nilai alas: "))
            tinggi: float = float(input("Masukkan nilai tinggi: "))

            match pilihan:
                case 1:
                    print(f"keliling = {hitung_keliling(alas, tinggi)}")
                case 2:
                    print(f"luas = {hitung_luas(alas, tinggi)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")