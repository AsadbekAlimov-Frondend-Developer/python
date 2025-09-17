# OOP vazifa
# 2-topshiriq Transport vositalari

class Transport:
    def __init__(self, nomi, tezligi):
        self.nomi = nomi
        self.tezligi = tezligi

    def harakat(self):
        print("Transport harakatlanmoqda")

trans = Transport("cobalt", 500)

trans.harakat()

# 3-topshiriq Avtomabil va velosiped nomli farzand classlar yarating.

class Transport:
    def __init__(self, nomi, tezligi):
        self.nomi = nomi
        self.tezligi = tezligi

    def harakat(self):
        print("Transport harakatlanmoqda.")

class Avtomabil(Transport):
    def harakat(self):
        print(f"{self.nomi} yo‘lda yuryapti. Tezligi: {self.tezligi} km/soat")

class Velosiped(Transport):
    def harakat(self):
        print(f"{self.nomi} pedal bosmoqda. Tezligi: {self.tezligi} km/soat")
avto = Avtomabil("Nexia", 100)
velo = Velosiped("super idol", 5)

avto.harakat()
velo.harakat()
