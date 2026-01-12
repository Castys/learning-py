#operator bitwise, operasi biner, binary
a = 9
b = 5

# bitwise OR (|)]
c = a | b
print('\n====or====')
print('nilai:', a, 'binary:', format(a, '08b'))
print('nilai:', b, 'binary:', format(b, '08b'))
print('-------------------------------(|)')
print('nilai:', c, 'binary:', format(c, '08b'))

# bitwise AND (&)
c = a & b
print('\n====and====')
print('nilai:', a, 'binary:', format(a, '08b'))
print('nilai:', b, 'binary:', format(b, '08b'))
print('-------------------------------(&)')
print('nilai:', c, 'binary:', format(c, '08b'))

# bitwise XOR (^)
c = a ^ b
print('\n====xor====')
print('nilai:', a, 'binary:', format(a, '08b'))
print('nilai:', b, 'binary:', format(b, '08b'))
print('-------------------------------(^)')
print('nilai:', c, 'binary:', format(c, '08b'))

# bitwise NOT (~)
c = ~a
print('\n====not====')
print('nilai:', a, 'binary:', format(a, '08b'))
print('-------------------------------(~)')
print('nilai:', c, 'binary:', format(c, '08b'))
print('-------------------------------(~)')
d= 0b0000001001
e= 0b1111111111
print('nilai:', d^e, 'binary:', format(d^e, '08b'))

#shifting

# shift right (>>)
c = a >> 2
print('\n====shift right====')
print('nilai:', a, 'binary:', format(a, '08b'))
print('-------------------------------(>> 2)')
print('nilai:', c, 'binary:', format(c, '08b'))

# shift left (<<)
c = a << 2
print('\n====shift left====')
print('nilai:', a, 'binary:', format(a, '08b'))
print('-------------------------------(<< 2)')
print('nilai:', c, 'binary:', format(c, '08b'))



