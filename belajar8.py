#operasi logika dan bboolean
#and, or, not, xor

#not
print("====NOT====")
a = False
c = not a
print("data a =", a)
print("--------NOT")
print("data c =", c)

#or (jika salah satu true maka hasilnya true)
print("====OR====")
a = False
b = False
c = a or b
print(a, "OR", b, "=", c)
a = False
b = True
c = a or b
print(a, "OR", b, "=", c)
a = True
b = False
c = a or b
print(a, "OR", b, "=", c)   
a = True
b = True
c = a or b
print(a, "OR", b, "=", c)


#and (jika dua-duanya true maka hasilnya true)
print("====AND====")
a = False
b = False
c = a and b
print(a, "AND", b, "=", c)
a = False
b = True
c = a and b
print(a, "AND", b, "=", c)
a = True
b = False
c = a and b
print(a, "AND", b, "=", c)   
a = True
b = True
c = a and b
print(a, "AND", b, "=", c)

#xor (jika salah satu true maka hasilnya true, jika dua-duanya sama maka false)
print("====XOR====")
a = False
b = False   
c = a ^ b
print(a, "XOR", b, "=", c)
a = False
b = True
c = a ^ b   
print(a, "XOR", b, "=", c)
a = True
b = False
c = a ^ b
print(a, "XOR", b, "=", c)
a = True
b = True
c = a ^ b
print(a, "XOR", b, "=", c)
