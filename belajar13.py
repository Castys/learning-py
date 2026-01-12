#operasi dan manipulasi string

#1. menyambung string (concatenate)
nama_depan = "Ucup"
nama_tengah = "Surucup"
nama_akhir = "Markucup"

nama_lengkap = nama_depan + nama_tengah + nama_akhir
print(nama_lengkap)

nama_lengkap = nama_depan + " " + nama_tengah + " " + nama_akhir
print(nama_lengkap)

#2. menghitung panjang string
panjang = len(nama_lengkap)
print("panjang " + nama_lengkap + "adalah", str(panjang))


#3. operator untuk string

# cek apakah ada komponen pada sebuah string
d = "d"
status = d in nama_lengkap
print("apakah" + d +  " ada di " + nama_lengkap + "," + str(status))

D = "D"
status = D in nama_lengkap
print("apakah" + D +  " ada di " + nama_lengkap + "," + str(status))

x = "x"
status = x not in nama_lengkap
print("apakah" + x +  " tidak ada di " + nama_lengkap + "," + str(status))

#mengulang string
print("wk" * 100)
print(100* "wk")

#4. indexing
print("index ke-0 :" + nama_lengkap[0])#dimulai dari 0
print("index ke-6 :" + nama_lengkap[6])#index bebas
print("index ke-(-1) :" + nama_lengkap[-1])#index dari belakang
print("index ke-(6,8) :" + nama_lengkap[6:8])#index dari 6 sampai 8
print("index ke-(0,2,4,6,8) :" + nama_lengkap[0:15])#index dari 0,2,4,6,8

#5. item paling kecil
print("item paling kecil :" + min(nama_lengkap))
#6. item paling besar
print("item paling besar :" + max(nama_lengkap))

ascli_code = ord(" ")
print("ascli code dari spasi :" + str(ascli_code))
data = 117
print("character dari ascli code 117 :" + chr(data))

#7. operator dalam bentuk method
data = "ucup surucup markucup"
jumlah = data.count("cup")
print("jumlah cup pada " + data + " adalah " + str(jumlah))