#data yang dimasukan pasti string
data = input("Masukkan data: ")
print("data = ", data, "type =", type(data))

#jika kita ingin mengambil float, maka
angka_float = float(input("Masukkan data float: "))
print("data = ", angka_float, "type =", type(angka_float))

#jika kita ingin mengambil integer, maka
angka = int(input("Masukkan data integer: "))
print("data = ", angka, "type =", type(angka))

#bagaimana dengan boolean?
biner = bool(int(input("Masukkan data boolean (0 atau 1): ")))
print("data = ",biner, "type =", type(biner))