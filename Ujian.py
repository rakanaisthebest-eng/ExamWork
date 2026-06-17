import time
print("Masukan Data2 Ini Untuk Mengikuti Seleksi Anggota Tim Basket!")
print("Nama")
print("Tinggi Badan")
print("Rata2 Nilai Rapor")
print("Tidak Memiliki Catatan Pelanggaran")
time.sleep(1)
n= str(input("Masukan Nama Anda: "))
t= int(input("Masukan Tinggi Badan Anda (cm): "))
t2 = True
r= int(input("Masukan Rata2 Nilai Rapor Anda: "))
r2 = True
p = str(input("Apakah Anda Memiliki Catatan Pelanggaran? (Y/n): "))
p2 = True

print("================================")
print("Nama:",n)
print("Tinggi Badan:",t,"cm")
print("Rata2 Nilai Rapor:",r)
print("Catatan Pelanggaran:",p)
if t <= 155:
    print("Maaf, Anda tidak memenuhi syarat untuk menjadi anggota tim basket.")
    t2 = False
elif t >= 201:
    print("Maaf, Nilai Tidak Masuk Akal, Silakan Masukan Tinggi Badan Yang Sesuai!(Dianggap Tidak Memenuhi Syarat)")
    t2 = False
elif t >= 155 and t < 201:
    print("Selamat, Anda memenuhi salah satu syarat untuk menjadi anggota tim basket!")
else:
    print("Input tidak valid. Silakan masukkan nilai tinggi badan yang sesuai.")

if r <= 75:
    print("Maaf, Anda tidak memenuhi syarat untuk menjadi anggota tim basket.")
    r2 = False
elif r >= 101:
    print("Maaf, Nilai Tidak Masuk Akal, Silakan Masukan Rata2 Nilai Rapor Yang Sesuai!(Dianggap Tidak Memenuhi Syarat)")
    r2 = False
elif r >= 75 and r < 101:
    print("Selamat, Anda memenuhi syarat untuk menjadi anggota tim basket!")
else:
    print("Input tidak valid. Silakan masukkan nilai rata-rata rapor yang sesuai.")

if p == "Y" or p == "y":
    print("Maaf, Anda tidak memenuhi syarat untuk menjadi anggota tim basket.")
    p2 = False
elif p == "n" or p == "N":
    print("Selamat, Anda memenuhi syarat untuk menjadi anggota tim basket!")
else:
    print("Input tidak valid. Silakan masukkan 'Y' atau 'n' untuk catatan pelanggaran.")
    print("================================")
a = "Selamat, Anda memenuhi semua syarat untuk menjadi anggota tim basket!"
b = "Anda Tidak Memenuhi Beberapa Syarat, Anda Tidak Lolos!"

if t2 == False or r2 == False or p2 == False:
    print(b)
elif t2 == True and r2 == True and p2 == True:
    print(a)