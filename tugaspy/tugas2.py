from datetime import date, datetime


Nama = input("Masukkan Nama: ")
print("data = ", Nama, "type =", type(Nama))

TempatLahir = input("Masukkan Tempat Lahir: ") 
print("data = ", TempatLahir, "type =", type(TempatLahir))

#menggunakan datetime strpetime untuk parsing tanggal lahir
tanggal_str = input("Masukkan Tanggal Lahir (DD-MM-YYYY): ")
TanggalLahir = datetime.strptime(tanggal_str, "%d-%m-%Y").date()
print("data = ", TanggalLahir.strftime("%d-%m-%Y"), "type =", type(TanggalLahir))

Alamat = input("Masukkan Alamat: ") 
print("data = ", Alamat, "type =", type(Alamat))

AsalSekolah = input("Masukkan Asal Sekolah: ")  
print("data = ", AsalSekolah, "type =", type(AsalSekolah))

JarakRumah = float(input("Masukkan Jarak Rumah ke Sekolah (dalam km): "))
print("data = ", JarakRumah, "type =", type(JarakRumah))

PekerjaanOrtu = input("Masukkan Pekerjaan Orang Tua: ") 
print("data = ", PekerjaanOrtu, "type =", type(PekerjaanOrtu))

GajiOrtu = int(input("Masukkan Gaji Orang Tua (dalam rupiah): "))
print("data = ", GajiOrtu, "type =", type(GajiOrtu))

jumlahSaudara = int(input("Masukkan Jumlah Saudara: "))
print("data = ", jumlahSaudara, "type =", type(jumlahSaudara))