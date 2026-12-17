# moshinalar = ["bmw", "Mercedes", "Chevrolet"]


# moshinalar.append("Porsche") # ohiriga yangi qiymat qoshamiz 

# moshinalar.insert(1,"bugatti") #biz hohlagan index joyga hohlagan element qoshamiz 

# moshinalar.remove("Chevrolet") # biz hohlagan elementni ochiramiz 

# moshinalar.pop() # ehirigi elementni ochiradi

# print(moshinalar)




##############     TOUPLE ##############



# QIYMATLARNI O'ZGARTIRIW MUMKIN EMAS
# () QAVSLAR IWLAYDI
# KOORDINATALAR UCHUN IDEAL!
# TEZROQ IWLAYDI (LISTGA NISBATAN)



# t = (10, 20 , 30)
# t [0]  # -> 10
# print(t)




#######  SET   #######


# TAKRORIY
#
#
#






########   LUG'AT   (dictionary)  #########


# odam = {"ism" : "Muhammadali",
#         "yosh": 14 ,
#         "shahar" : "Nomongonlik"}

# odam ["shahar"] = "Shvetsariya"

# print(odam["ism"], odam["shahar"])





## Kalitlarni topish (keys) bilan 

# odam = {"ism" : "Muhammadali",
#         "yosh": 14 ,
#         "shahar" : "Nomongonlik"}

# odam ["shahar"] = "Shvetsariya"

# print(odam.keys())











###############    DEF funksiyasi   ############### 


# def qoshish(a, b):
#     natija = a + b
#     return natija


# #chiqariw

# javob = qoshish(3, 5)
# print(javob) # -> 8





# try:
#     son = int(input("Son kiriting: "))
#     natija = 100 / son
    
# except ZeroDivisionError:
#     print("0 ga bo'linmaydi")

# except ValueError:
#     print("Faqat son")
    
# finally:
#     print("tugadi")
    
    








###############################           objectlar yoki professional kod             ###############################







# class Odam:
#     def __init__(self, ism, yosh):
#         self.ism = ism
#         self.yosh = yosh
        
        
#     def salom_de(self):
#         print(f"salom, {self.ism}!")
        
        
        
        
# ####  obyekt yaratish


# ali = Odam("Ali", 20)
# ali.salom_de()
# bunyod = Odam("bunyod", 24)





















# class Talaba:
#     def __init__(self, ism, yosh, kurs):
#         self.ism = ism
#         self.yosh = yosh
#         self.kurs = kurs
        
#     def malumot(self):
#         print("Ism", self.ism)
#         print("yosh", self.yosh)
#         print("kurs", self.kurs)
        
#     def darsga_keldi(self):
#         print(f"darsga keldi, {self.ism}")        
        
        
        
# ####  obyekt yaratish


# talaba1 = Talaba("Ali", 20, "AI")
# talaba2 = Talaba("Vali", 21, "SMM")


# talaba1.malumot()
# talaba2.malumot()

# talaba1.darsga_keldi()


