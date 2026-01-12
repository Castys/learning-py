#operasi koparasi
#setiap hasil dari operasi komparasi adalah boolean
# <,>,<=,>=,==,!=,is,is not

a = 4
b = 2

#lebih dari >
hasil = a > 3
print(a, ">", 3, "=", hasil)
hasil = b > 3
print(b, ">", 3, "=", hasil)
hasil = b > 2
print(b, ">", 2, "=", hasil)

#kurang dari <
hasil = a < 3
print(a, "<", 3, "=", hasil)
hasil = b < 3
print(b, "<", 3, "=", hasil)
hasil = b < 2
print(b, "<", 2, "=", hasil)

#lebih dari sama dengan >=
hasil = a >= 4
print(a, ">=", 4, "=", hasil)
hasil = b >= 3
print(b, ">=", 3, "=", hasil)
hasil = b >= 2
print(b, ">=", 2, "=", hasil)

#kurang dari sama dengan <=
hasil = a <= 3
print(a, "<=", 3, "=", hasil)
hasil = b <= 3
print(b, "<=", 3, "=", hasil)
hasil = b <= 2
print(b, "<=", 2, "=", hasil)

#sama dengan ==
hasil = a == 4
print(a, "==", 4, "=", hasil)
hasil = b == 4
print(b, "==", 4, "=", hasil)

    
#tidak sama dengan !=
hasil = a != 4
print(a, "!=", 4, "=", hasil)
hasil = b != 4
print(b, "!=", 4, "=", hasil)

x=5 #ini adalah assignment membuat onjek 
y=6
print("nilai x =", x,",id = ",hex(id(x)))
print("nilai y =", y,",id = ",hex(id(y)))
hasil = x is y
print(x, "is", y, "=", hasil)


print('======= onject identity (is not)')
x=5
y=5
print("nilai x =", x,",id = ",hex(id(x)))
print("nilai y =", y,",id = ",hex(id(y)))
hasil = x is not y
print(x, "is not", y, "=", hasil)


x=5 #ini adalah assignment membuat onjek 
y=6
print("nilai x =", x,",id = ",hex(id(x)))
print("nilai y =", y,", id = ",hex(id(y)))
hasil = x is not y  
print(x, "is not", y, "=", hasil)

