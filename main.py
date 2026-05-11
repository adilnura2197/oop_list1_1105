class Talaba:
    def __init__(self, ism):
        self.ism = ism
        self.fanlar = []

    def fan_qosh(self, fan):
        self.fanlar.append(fan)

    def info(self):
        print(self.ism, self.fanlar)


t1 = Talaba("Ali")
t1.fan_qosh("Matematika")
t1.fan_qosh("Ingliz tili")
t1.info()
