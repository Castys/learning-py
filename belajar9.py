# latihan operator logika komparasi
# membuat area rentang dari angka

inputUser = float(input("masukkan angka yang bernilai\nkurang dari 3 \natau \nlebih dari 10\n:"))

#++++++3----------
#memeriksa angka kurang dari 3
isKurangDari = (inputUser < 3)
print("kurang dari 3 =", isKurangDari)

#------------10++++++----
#memeriksa angka lebih dari 10
isLebihDari = (inputUser > 10)
print("lebih dari 10 =", isLebihDari)

#++++++3----------10+++++++++
isCorrect = isKurangDari or isLebihDari
print("angka yang anda masukkan =", isCorrect)

#++++++++10------
#kurang dari 10
isKurangDari = (inputUser < 10)
print("kurang dari 10 =", isKurangDari)

#------3++++++++++10------
isCorrect = isKurangDari and isLebihDari
print("angka yang anda masukkan =", isCorrect)