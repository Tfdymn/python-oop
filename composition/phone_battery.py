class Battery:
    def charge(self):
        print("Charging")
class Phone:
    def __init__(self):
        self.battery = Battery()
    def charge_phone(self):
        self.battery.charge()
iphone = Phone()
iphone.charge_phone()