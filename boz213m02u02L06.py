word = input("Bulmak istediğiniz sözcüğü girin: ").upper()
strn = input("Aramak istediğiniz stringi girin: ").upper()

bulundu = True
start = 0

for harf in word:
    yer = strn.find(harf, start)
    if yer == -1:
        bulundu = False
        break
    start = yer + 1

if bulundu:
    print("Evet")
else:
    print("Hayır")
