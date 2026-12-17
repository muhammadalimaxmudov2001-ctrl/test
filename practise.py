# mowna = {"ism" : "BMW",
#         "yosh": 2026 ,
#         "shahar" : "Germaniya" ,
#         "rangi" : "tilla rang",
#         "Narxi" : "840 000 $"}



# print(mowna["ism"], mowna["shahar"] , mowna["rangi"], mowna["yosh"] , mowna["Narxi"])

















# mowna = {"ism" : "BMW",
#         "yosh": 2026 ,
#         "shahar" : "Germaniya" ,
#         "rangi" : "tilla rang",
#         "Narxi" : "840 000 $"}

# print(mowna.keys())
# print(mowna.values())



# for kalit , qiymat in mowna.items():  #### AYNAN MAWEY ENG KK LIGI
#     print(kalit, qiymat)












# jyurnal = {"Muhammad ali" : 100000,
#           "Jahongir" : 8,
#           "Zoir" : 7.5,
#           "dumbulbek" : 2,
#           "bekzor" : -1}

# for isimlar, baholar in jyurnal.items():
#     print(isimlar, baholar)





# jurnal = {"Muhammad ali" : 10,
#           "yusuf" : 7,
#           "Ahror" : 5,
#           "Sumbul oga" : 4,
#           "Bekmurod" : 2}



    

# eng_yuqori_ball = min(jurnal.values())
# eng_pas_ball = max(jurnal.values())
# print(f"Alochi {eng_yuqori_ball}, ikkichi {eng_pas_ball}")
























####################################        O'TA KATTA AMALYOT        ####################################







# print("mening ismim  ali")

# print("Men 16 yoshdaman")

# print("Namangandanman")









# ism = "muhammadali"
# yosh = 15
# print(f"ismim  {ism}, yoshim {yosh}")










# a = 7

# b = 5

# print(a+b)

# print(a-b)

# print(a*b)













# lulu = input("Isminigizni kiriting: ")

# print(f"Salom {lulu}")












# a = int(input("Sonni kiriting: "))

# b = int(input("2 Sonni kiriting: "))

# print(f"siz aytgan son {a+b} bo'ldi")












# a = int(input("Yilingizni kiriting: "))

# eski_yil = 2026

# yangi_yil = eski_yil - a

# print(f"Siz {yangi_yil} yowdasiz")














# for i in range(1,20):
#     if i % 2:
#         print(f"{i} Toq son ")
#     else:
#         print(f"{i} juft son ")
















# jurnal = {10,
#           5,
#           15}


# eng_yuqori_ball = min(jurnal)
# eng_pas_ball = max(jurnal)
# print(f"Eng yuqori ball {eng_yuqori_ball}, Eng past ball {eng_pas_ball}")









# baho = int(input("Baho kiriting: "))

# if baho >= 5 :
#     print("Alo")
    
# elif baho == 4 :
#     print("Yaxwi")
    
# else :
#     print("yomon")    













# for i in range(1,11):
#     print(i)















# for i in range(1, 31):
#     if i % 3 == 0:
#         print(i)  















# i = 2
# while i <= 10:
#     print(i)
#     i += 2















# yigindi = 0
# son = 1

# while son <= 10:
#     yigindi += son
#     son += 1

# print(yigindi)













# son = 5

# while son >= 1:
#     print(son)
#     son -= 1

# print("Start!")
















# mevalar = ["olma", "anor", "uzum"]

# print(mevalar[0])

# mevalar.append("taxir xurmo")

# print(mevalar)















# baholiii = [5, 4, 5, 3]

# print("Yig'indi:", sum(baholiii))
# print("Soni:", len(baholiii))















#################    KALKULATOR    ##################






# print("===== CALCULATOR =====")

# num1 = int(input("Birinchi sonni kiriting: "))
# operator = input("Amalni kiriting (+, -, *, /): ")
# num2 = int(input("Ikkinchi sonni kiriting: "))

# if operator == "+":
#     print("Natija:", num1 + num2)

# elif operator == "-":
#     print("Natija:", num1 - num2)

# elif operator == "*":
#     print("Natija:", num1 * num2)

# elif operator == "/":
#     if num2 != 0:
#         print("Natija:", num1 / num2)
#     else:
#         print("0 ga bo'lish mumkin emas!")

# else:
#     print("Noto'g'ri amal kiritildi!")
























##########################           KALKULATORIM           ########################


# def qoshish(a, b):
#     natija = a + b
#     return natija

# def kopaytirish(a, b):
#     natija = a * b
#     return natija

# def ayrish(a, b):
#     natija = a - b
#     return natija

# def bolish(a, b):
#     natija = a / b
#     return natija

# try:
#     a = int(input("Birinchi sonni kiriting: "))
#     b = input("Amal kiriting (+, -, * , / ): ")
#     c = int(input("Ikinchi sonni kiriting: "))
    
#     if b == "+":
#         javob = qoshish(a, c)
#         print(javob)
        
#     elif b == "-":
#         javob = ayrish(a,c)
#         print(javob)
        
        
#     elif b == "-":
#         javob = ayrish(a,c)
#         print(javob)
        
        
#     elif b == "*":
#         javob = kopaytirish(a,c)
#         print(javob)    
        
        
        
        
#     elif b == "/":
#         javob = bolish(a,c)
#         print(javob)       

# except:
#     print("xatolik bor")
























    












































# def qoshish():
#     nom = input("Nima narsa oldingiz?: ")
#     summa = int(input("narxichi?: "))

#     fayl = open("alibe.txt", "a")
#     fayl.write(nom + str(summa) + " so'm\n")
#     fayl.close()

#     print("Harajat qo'shildi!")

# def korish():
#     fayl = open("harajatlar.txt", "r")
#     print(fayl.read())
#     fayl.close()

# while True:
#     print("1. Harajat qo'shish")
#     print("2. Harajatlarni ko'rish")
#     print("3. Chiqish")

#     tanlov = input("Tanlang: ")

#     if tanlov == "1":
#         qoshish()
#     elif tanlov == "2":
#         korish()
#     elif tanlov == "3":
#         break
#     else:
#         print("Summa xatoku okomla!")
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
  
  


# def qoshish():
#     nom = input("nma oldingiz okomla: ")
#     summa = int(input("nichpulga: "))

#     with open("alibe.txt", "a") as fayl:
#         fayl.write(nom + " - " + str(summa) + " so'm\n")

#     print("Harajat qo'shildi!")


# def korish():
#     with open("harajatlar.txt", "r") as fayl:
#         print(fayl.read())


# while True:
#     print("\n1. Harajat qo'shish")
#     print("2. Harajatlarni ko'rish")
#     print("3. Chiqish")

#     tanlov = input("Tanlang: ")

#     if tanlov == "1":
#         qoshish()
#     elif tanlov == "2":
#         korish()
#     elif tanlov == "3":
#         break
#     else:
#         print("Noto'g'ri tanlov!")
        
        
        
        
        
        
        
        
        
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 




class Car:
    def __init__(self, brend, yili, ishlab_chiqarilgan_joy):
        self.brend = brend
        self.yili = yili
        self.ishlab_chiqarilgan_joy = ishlab_chiqarilgan_joy
        
    def malumot(self):
        print("Brend", self.brend)
        print("yili", self.yili)
        print("ishlab chiqarilgan joyi", self.ishlab_chiqarilgan_joy)
        
    def sotuvga_keldi(self):
        print(f"moshina sotuvga keldi, {self.brend}")        
        
        
        
####  obyekt yaratish


moshina1 = Car("BMW", 2026, "Germaniya")


moshina1.malumot()

moshina1.sotuvga_keldi()       
        