nilai = int(input("Masukkan nilai: "))
absensi = int(input("Masukkan absensi: "))

if nilai > 70 and absensi > 50:
    print("Lulus")
elif (nilai < 70 and absensi > 70) or (nilai > 70 and absensi < 50):
    print("Perbaikan")
else:
    print("Tidak lulus dan tidak bisa perbaikan")