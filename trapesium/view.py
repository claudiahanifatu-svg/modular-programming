import os

from trapesium.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Trapesium")
        print("--------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            os.system("cls")
            break

        match pilihan:
            case 1:
                sisi_atas: float = float(input("Masukkan panjang sisi atas: "))
                sisi_bawah: float = float(input("Masukkan panjang sisi bawah: "))
                sisi_miring_kiri: float = float(input("Masukkan panjang sisi miring kiri: "))
                sisi_miring_kanan: float = float(input("Masukkan panjang sisi miring kanan: "))
                print(
                    f"keliling = {hitung_keliling(sisi_atas, sisi_bawah, sisi_miring_kiri, sisi_miring_kanan)}"
                )
            case 2:
                sisi_sejajar: float = float(input("Masukkan panjang sisi sejajar pertama: "))
                sisi_sejajar_bawah: float = float(input("Masukkan panjang sisi sejajar kedua: "))
                tinggi_trapesium: float = float(input("Masukkan tinggi trapesium: "))
                print(f"luas = {hitung_luas(sisi_sejajar, sisi_sejajar_bawah, tinggi_trapesium)}")
            case _:
                print("Pilihan tidak sesuai. Silakan ulangi lagi.")