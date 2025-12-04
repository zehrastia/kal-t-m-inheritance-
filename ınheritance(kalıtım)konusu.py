class Calisan:
    zam_orani = 1.1

    def __init__(self, isim, soyisim, maas):
        self.isim = isim
        self.soyisim = soyisim
        self.maas = maas
        self.email = isim + soyisim + "@sirket.com"

    def bilgileri_goster(self):
        return "AD: {}  SOYAD: {}  MAAS: {}  EMAIL: {}".format(
            self.isim, self.soyisim, self.maas, self.email
        )

class Yazilimci(Calisan):
    zam_orani = 1.2

    def __init__(self, isim, soyisim, maas, bildigi_dil):
        super().__init__(isim, soyisim, maas)
        self.bildigi_dil = bildigi_dil

    def bilgileri_goster(self):
        temel_bilgi = super().bilgileri_goster()
        return temel_bilgi + "  DİL: {}".format(self.bildigi_dil)

# Nesneleri oluşturma
calisan1 = Calisan("ALİ", "YARIM", 90000)
calisan2 = Calisan("VELİ", "DEMİR", 95000)

yazilimci1 = Yazilimci("AYSE", "YILDIZ", 60000, "PYTHON")
yazilimci2 = Yazilimci("FATMA", "AY", 40000, "JAVA")

# Çıktı
print(calisan2.bilgileri_goster())
print(yazilimci1.bilgileri_goster())

