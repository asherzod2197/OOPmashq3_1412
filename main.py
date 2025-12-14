# 1
class Taom:
    def __init__(self, nom, narx):
        self.nom = nom
        self.narx = narx


class Restoran:
    def __init__(self):
        self.taomlar = []

    def taom_qosh(self, taom):
        self.taomlar.append(taom)

    def umumiy_narx(self):
        jami = 0
        for taom in self.taomlar:
            jami += taom.narx
        return jami

t1 = Taom("Osh", 30000)
t2 = Taom("Somsa", 8000)
t3 = Taom("Choy", 3000)

r1 = Restoran()
r1.taom_qosh(t1)
r1.taom_qosh(t2)
r1.taom_qosh(t3)

print("Umumiy narx:", r1.umumiy_narx(), "so'm")


# 2
class Kompyuter:
    def __init__(self, model, ram, disk_hajmi):
        self.model = model
        self.ram = ram        
        self.disk_hajmi = disk_hajmi 

    def malumot(self):
        return f"Model: {self.model}, RAM: {self.ram}GB, Disk: {self.disk_hajmi}GB"

    def ram_yangila(self, yangi_ram):
        self.ram = yangi_ram

k1 = Kompyuter("HP Pavilion", 8, 512)

print(k1.malumot())
k1.ram_yangila(16)
print(k1.malumot())

