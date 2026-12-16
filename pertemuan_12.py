#LATIHAN

def hitung_luas_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    print(f"Luas persegi panjang: {luas}")

hitung_luas_persegi_panjang(5,10)

def volume_balok(panjang, lebar, tinggi):
    volume = panjang * lebar * tinggi
    print(f"Volume balok: {volume}")

volume_balok(5, 10, 3)


def luas_lingkaran(jari_jari):
    luas = 3.14 * (jari_jari ** 2)
    print(f"luas lingkaran: {luas}")

luas_lingkaran(7)


import math

def hitung_volume_bola(jari_jari):
    volume = (4 / 3) * math.pi * (jari_jari ** 3)
    print(f"volume bola: {volume}")
    return volume

hitung_volume_bola(5)