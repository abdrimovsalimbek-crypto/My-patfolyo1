# 1
# ism=input("ism kiritng:").title().strip()
# print(ism)
# 2
# email = input("E-pochta: ").strip()
# if "@gmail.com" in email:
#     print("Togri")
# else:
#     print("notogri")
# 5
# parol=input("parol kiriting:")
# kharf=False
# chharf=False
# raqam=False
# for i in parol:
#     if i.isupper():
#         kharf=True
#     elif i.islower():
#         chharf=True
#     elif i.isdigit:
#         raqam=True
    
# if kharf and chharf and raqam and len >=8:
#     print("ishonchli parol")
# else:print("ishonchsiz")

# 4
# matn = input("Matn kiriting: ")
# if "urgent" in matn.lower():
#     print("togri")
# else:
#     print("hato")

# while x:
#     print(x)
#     x+=1
#     sora=input("davom etasizmi? (ha/yo'q): ")
#     if sora=="ha":
#         break
# ##################################################while True:################################################################
#########################################################print("men seni otangman")###########################################


# talabalar = ['ixlosbek,abduvaid,jamshid,humoyun']
# def bahollash(talaba,baho):
#     natija = {
#     "talaba_ism":talaba,
#     "talaba_bahosi":baho,
#       } 
#     return natija
# student=[]
# def baholash():
#     while talabalar:
#         talaba=talabalar.pop()
#         baho=input(f"{talabalar}ning bahosini kiriting: ")  
#         student.append(bahollash(talaba=talabalar,baho=baho))
#     return student
# yakun=baholash()
# print(yakun)

# # for oquvchi, ball in yakun:
# #     print(f"talaba")


# bozor_m=[]
# while True:
#     bozor=input("mashina bozordan qanday mashina olasiz:")
#     mashina_rangi = input("mashina rangi: ")
#     mashina_modeli = input("mashina modeli: ")
#     mashina_yili = input("mashina yili: ")
#     mashina_narxi = input("mashina narxi: ")
#     bozor_m.append({bozor: {"rangi": mashina_rangi, "modeli": mashina_modeli, "yili": mashina_yili, "narxi": mashina_narxi}})
#     takror=input("yana mashina olasizmi? (ha/yo'q): ")
#     if takror=="yo'q":
#         ## print(bozor_m)
#         break
# print(f"Siz olgan mashinalar: {bozor_m}")






# def bilan ishlash 


# talaba=[]
# def baholash(ism,baho,maktab):
#     natija = {
#         "ism": ism,
#         "baho": baho,
#         "maktab": maktab
#     }
#     return natija
# while True:
#     ism=input("talaba ismi: ")
#     baho=input("talaba bahosi: ")
#     maktab=input("maktab: ")
#     talaba.append(baholash(ism,baho,maktab))
#     talaba.append(baho)
#     talaba.append(maktab)
#     takror=input("yana talaba qo'shasizmi? (ha/yo'q): ")
#     if takror=="yo'q":
#         break
# print(talaba)








# while sikl bvilan ishlash



# talaba=[]
# while True:
#     ism=input("talaba ismi: ")
#     baho=input("talaba bahosi: ")
#     maktab=input("maktab: ")
#     talaba.append(ism)
#     talaba.append(baho)
#     talaba.append(maktab)
#     takror=input("yana talaba qo'shasizmi? (ha/yo'q): ")
#     if takror=="yo'q":
#         break
# print(talaba)
 

# import random
# for i in range(3):
#      bot_o=random.randint(1,10)
#      bot_2=random.randint(10,50)
#      siz_o=int(input(f"{i}son kiriting{bot_o}+{bot_2}:"))
#      if bot_o + bot_2==siz_o:
#           print("siz topdingiz 1 bal qoshildi")
#      else:
#           print("topolmading")





# from  transliterate  import to_cyrillic, to_latin

# matn=input("matn kiriting:")
# lotin=False
# krill=False
# for i in matn:
#      if "a"<=i<="z" or "A"<=i<="Z":
#           lotin=True
#      elif "а"<=i<="я" or "А"<=i<="Я":
#           krill=True
# if lotin and not krill:
#      # print("Matn lotin yozuvda")
#      KRIL=to_cyrillic(matn)
#      print( KRIL)
# elif krill and not lotin:
#      # print("Matn kiril yozuvda")
#      LATIN=to_latin(matn)
#      print(LATIN)
# elif lotin and krill:
#      print("Matn aralash yozuvda")
# else:
#      print("Matn yozing")
# import random
# men=int(input("son kiriting: "))
# kampyuter=0
# while True:
#     bot=random.randint(1,10)
#     if men==bot:
#         print(f"bot {kampyuter} urinishda topdi")  
#         break
#     else:
#         print("kampyuter topolmadi")
#         kampyuter+=1
# soz=["nexia","malibu","gentra","cobalt"]
# import random
# rand=random.choice(soz)
# yulduzcha=len(rand)*"*"
# urinish=0
# while True:
#     print(f"yashirin sozni harf kiritib toping: {yulduzcha}")
#     harf=input("harf kiriting: ")
#     royhat=list(yulduzcha)
#     urinish+=1
#     if harf in rand:
#         indeks=rand.find(harf)
#         royhat[indeks]=harf
#         yulduzcha="".join(royhat)
#         print(yulduzcha)
#         if "*" not in yulduzcha:
#             print(f"tabriklaymiz topdingiz {rand} {urinish} urinishda topdingiz")
#             break




# from wordlar import attributes
# import random
# rand=random.choice(attributes)
# yulduzcha=len(rand)*"*"
# urinish=0
# while True:
#     print(f"yashirin sozni harf kiritib toping: {yulduzcha}")
#     harf=input("harf kiriting: ")
#     royhat=list(yulduzcha)
#     urinish+=1
#     takror=[]
#     for i in range(len(rand)):
#         if rand[i]==harf:
#             takror.append(i)
#     for soz in takror:
#         royhat[soz]=harf
#         yulduzcha="".join(royhat)
#         print(yulduzcha)
#         if "*" not in yulduzcha:
#             print(f"tabriklaymiz topdingiz {rand} {urinish} urinishda topdingiz")
#             break


# print("twinkle twinkle little star, \n \thow i wonder what you are! \n \t\tup above the world so high, \n \t\tlike a diamond in the sky. \n twinkle twinkle little star, \n \thow i wonder what you are!")
# import sys
# print(sys.version)

# import sys
# import time
# hozirgi = time.localtime()
# print(hozirgi)



















# TELEFON = input("telefon raqamingizni kiriting:")
# if TELEFON.startswith("+99897") and len(TELEFON) == 13:
#     print("mobiuz kampaniya")
# elif TELEFON.startswith("+99899") and len(TELEFON) == 13:
#     print("uzmobile kampaniya")
# elif TELEFON.startswith("+99888") and len(TELEFON) == 13:
#     print("mobiuz kampaniya")
# else:
#     print("Raqam noto'g'ri")



# faylk ={
#     ".docs":"word fayl",
#     ".xlsx" :"excel fayl",
#     ".pptx" :"powerpoint fayl"
# }
# fayl=input("fayl nomini kiriting:")
# for kalit,qiymat in faylk.items():
#     if fayl.endswith(kalit):
#         print(fayl,qiymat)
#         break

# import calendar
# yil = int(input("Yilni kiriting: "))
# oy = int(input("Oyni kiriting: "))
# print(calendar.month(yil, oy))


# from datetime import date
# boshlanish=date(2025,9,17)
# yakun=date(2025,10,7)
# kunlar=yakun-boshlanish
# print(kunlar.days)


# son=[10,20,30,40,50]
# for i in son:
#     del son[3]
# print(son)


