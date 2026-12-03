def hitung_luas(sisi_sejajar: float, sisi_sejajar_bawah: float, tinggi_trapesium: float) -> float:
    return 0.5 * (sisi_sejajar + sisi_sejajar_bawah) * tinggi_trapesium

def hitung_keliling(sisi_atas: float, sisi_bawah: float, sisi_miring_kiri: float, sisi_miring_kanan: float) -> float:
    return sisi_atas + sisi_bawah + sisi_miring_kiri + sisi_miring_kanan