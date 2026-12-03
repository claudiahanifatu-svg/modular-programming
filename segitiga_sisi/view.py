import os

from segitiga_sisi.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Sisi")
        print("-----------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            os.system("cls")
            break
        else:
            alas = float( input("Masukkan nilai alas: ") )
            tinggi = float( input("masukkan nilai tinggi: ") )
            sisi_miring = float( input("masukkan nilai sisi miring: "))
            match pilihan:
                case 1:
                    print(f"keliling = {hitung_keliling(sisi_miring, alas)}")
                case 2:
                    print(f"luas = {hitung_luas(alas, tinggi)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")