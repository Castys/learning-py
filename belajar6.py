#operasi aritmatika
a = 10
b = 3

# penjumlahan
hasil = a + b
print(a, "+", b, "=", hasil)
# pengurangan
hasil = a - b
print(a, "-", b, "=", hasil)
# perkalian
hasil = a * b
print(a, "*", b, "=", hasil)
# pembagian
hasil = a / b
print(a, "/", b, "=", hasil)
# modulus
hasil = a % b
print(a, "%", b, "=", hasil)
# pangkat
hasil = a ** b
print(a, "**", b, "=", hasil)
# floor division
hasil = a // b
print(a, "//", b, "=", hasil)
# operasi gabungan
hasil = (a + b) * (a - b)
print("(", a, "+", b, ") * (", a, "-", b, ") =", hasil)

#proritas operasi, operational precedence

# 1. ()
# 2. exponen **
# 3. perkalian dan teman-temannya * / % //
# 4. pertambahan dan pengurangan + -

x = 3
y = 2
z = 4


hasil = x** y * (z+y) / y - y % z // x
print(x, "**", y, "* (", z, "+", y, ") /", y, "-", y, "%", z, "//", x, "=", hasil)

hasil = x + y * z
print(x, "+", y, "*", z, "=", hasil)

#kurung akan mengambil langka paling pertama
hasil = (x + y) * z
print("(", x, "+", y, ")*", z, "=", hasil)
