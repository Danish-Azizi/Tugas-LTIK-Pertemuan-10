"""
Nama: Danish Azizi
NIM: 2508325
Kelas: 1A
"""


jamMulai = int(input("Input mulai:\nJam: "))*60*60
menitMulai = int(input("Menit: "))*60
detikMulai = int(input("Detik: "))
totalMulai = jamMulai + menitMulai + detikMulai

jamSelesai = int(input("Input selesai:\nJam: "))*60*60
menitSelesai = int(input("Menit: "))*60
detikSelesai = int(input("Detik: "))
totalSelesai = jamSelesai + menitSelesai + detikSelesai

def selisih (a, b):
    totalSelisih = b - a
    detikSelisih = totalSelisih % 60
    menitSelisih = int((totalSelisih-detikSelisih)/60)%60
    jamSelisih = int((totalSelisih-(detikSelisih+menitSelisih*60))/3600)
    return detikSelisih,menitSelisih, jamSelisih

hasilSelisih = selisih(totalMulai, totalSelesai)
print(f"Hitung selisih:\n{hasilSelisih[2]} Jam - {hasilSelisih[1]} Menit - {hasilSelisih[0]} detik")



"""
Nama: Danish Azizi
NIM: 2508325
Kelas: 1A
"""

kesempatan = 3
username = "Daspro2023"
password = "Latihan"

inputUsername = input("Masukkan Usename: ")
while kesempatan > 0 :
    kesempatan -= 1
    inputPassword = input("Masukkan Password: ")
    if (password == inputPassword):
        print("Selamat Anda berhasil Login")
        break
    elif (kesempatan >0):
        print(f"Password salah! Kesempatanmu tersisa {kesempatan} kali lagi")
    elif (kesempatan==0):
        print("Kesempatan anda sudah habis, anda akan keluar dari menu login")