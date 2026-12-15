

anbar=[]
kol=[]
daramad=[]
frozane=[]



def forosh(tedad:int,daramad:int,qforosh:80)->list:


     if tedad<=anbar:
      anbar-=tedad
      kol+=tedad
      daramad+=tedad*qforosh
      frozane.append(tedad)
      print("forosh anjam shod!")
     else:
        print("mojodi anbar kafi nist!")