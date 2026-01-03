# 1
son = int(input("Faktoriali hisoblanadigan sonni kiriting: "))

faktorial = 1
for i in range(1, son + 1):
    faktorial *= i

print(f"{son}! = {faktorial}")


# 2
matn = input("Matn kiriting: ")
teskari = matn[::-1]
print("Teskari matn:", teskari)


# 3
matn = input("Matn kiriting: ")
unlilar = "aeiouAEIOU"
sanoq = 0

for harf in matn:
    if harf in unlilar:
        sanoq += 1

print("Unli harflar soni:", sanoq)


# 4
son1 = float(input("1-sonni kiriting: "))
son2 = float(input("2-sonni kiriting: "))
amal = input("Amalni kiriting (+, -, *, /): ")

if amal == "+":
    print("Natija:", son1 + son2)
elif amal == "-":
    print("Natija:", son1 - son2)
elif amal == "*":
    print("Natija:", son1 * son2)
elif amal == "/":
    if son2 != 0:
        print("Natija:", son1 / son2)
    else:
        print("0 ga bo‘lish mumkin emas!")
else:
    print("Noto‘g‘ri amal kiritildi!")


# 5
soz = input("So‘z kiriting: ")
soz_kichik = soz.lower()

if soz_kichik == soz_kichik[::-1]:
    print("Bu so‘z palindrom.")
else:
    print("Bu so‘z palindrom emas.")
