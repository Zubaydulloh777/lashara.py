
ism_fam = "Mening ismim Zubaydulloh"

sozlar = ism_fam.split()
if len(sozlar) >= 2:
    familiya = sozlar[-1]  
    print("Familiya:", familiya.upper())
else:
    print("Faqat bitta so'z bor.")

gap = "Mening ismim Zubaydulloh"

sozlar = gap.split()
if sozlar:
    print("Birinchi so'z uzunligi:", len(sozlar[0]))

matn = "Mening ismim Zubaydulloh"
qidir = "ismim"

sozlar = matn.split()
if qidir in sozlar:
    indeks = sozlar.index(qidir)
    print(f"'{qidir}' so'zi topildi. Indeksi: {indeks}")
else:
    print("So'z topilmadi.")

matn = "Mening ismim Zubaydulloh"

sozlar = matn.split()
if sozlar:
    print("Oxirgi so'z:", sozlar[-1])

matn = "Mening ismim Zubaydulloh"

sozlar = matn.split()
if sozlar:
    indeks = len(sozlar) // 2
    print("O'rtadagi so'z:", sozlar[indeks])
