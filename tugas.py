# 1. Perkenalan
nama = input("Masukkan nama: ")
kampus = input("Masukkan nama kampus: ")
nim = input("Masukkan NIM: ")

print(f"Perkenalkan Nama saya {nama}, saya kuliah di {kampus} dengan NIM {nim}")

# 2. Menghitung Luas Segitiga
print("\n Luas Segitiga ")
alas = float(input("Masukkan alas segitiga: "))
tinggi = float(input("Masukkan tinggi segitiga: "))

luas_segitiga = 0.5 * alas * tinggi
print(f"Luas Segitiga = {luas_segitiga}")

# 3. Menghitung Keliling, Luas & Volume Balok
print("\n Menghitung Keliling, Luas & Volume Balok ")
p = float(input("Masukkan panjang: "))
l = float(input("Masukkan lebar: "))
t = float(input("Masukkan tinggi: "))

keliling_balok = 4 * (p + l + t)
luas_balok = 2 * (p*l + p*t + l*t)
volume_balok = p * l * t

print(f"Keliling Balok = {keliling_balok}")
print(f"Luas Balok = {luas_balok}")
print(f"Volume Balok = {volume_balok}")

# 4. Menghitung Keliling, Luas & Volume Kubus
print("\n Menghitung Keliling, Luas & Volume Kubus ")
s = float(input("Masukkan sisi kubus: "))

keliling_kubus = 12 * s
luas_kubus = 6 * (s ** 2)
volume_kubus = s ** 3

print(f"Keliling Kubus = {keliling_kubus}")
print(f"Luas Kubus = {luas_kubus}")
print(f"Volume Kubus = {volume_kubus}")