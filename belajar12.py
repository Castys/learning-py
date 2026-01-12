data = "ini adalah string"
print(data)
print(type(data))

# # 1. cara membuat string
# A. dengan mengunakan single quote ('...')
# B. dengan mengunakan double quote ("...")

data = 'menggunakan single quote'
print(data)

data = "menggunakan double quote"
print(data)

print('"Halo, apa kabar?"')
print("'Halo, apa kabar?'")
print("ini adalah hari jum'at")

# 2. menggunakan tanda \

#membuat tanda ' menjadi string
print('mari shalat jum\'at')
print('g\'day,isn\'t it?')

#backslash
print("c:\\user\\ucup")

#tab
print("ucup\t\t\totong, semakin jauhan")

#backspace
print("ucup\botong, jadi deketan")

#newline
print("baris pertama\nbaris kedua") # LF -> line feed -> unix, macos, linux
print("baris pertama\rbaris kedua") # CR -> carriage return -> commodore, acorn, lisp
print("baris pertama\r\nbaris kedua") # CRLF -> line feed carriage return -> windows

#string literal atau raw

#hati-hati
print('C:\new folder') #akan salah path nya

#menggunakan raw string
print(r'C:\new folder')

#multiline literal string
print(r"""
      Nama : Ucup Surucup
      Kelas : 12 RPL 2
      """)

#multiple literal string dan raw
print(R"""
      Nama : Ucup Surucup
      Kelas : 12 RPL 2
      Website : www.ucupsurucup.com/newID
      """)
