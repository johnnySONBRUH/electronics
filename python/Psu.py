import time
class Psu():
    def __init__(self,voltage,power,cathode):
        self.voltage = voltage
        self.power = power
        self.current = power / voltage
        self.cathode = cathode
        self.type = 'PSU'
    def receiveValues(self,voltage = 0,current = 0):
        self.passOnValues()
    def passOnValues(self):
        print(self.returnStats())
        time.sleep(1)
        self.cathode.receiveValues(voltage = self.voltage,current = self.current)
    def returnStats(self):
        return f'Type: {self.type} \n Voltage: {self.voltage} volts \n Power: {self.power} watts \n Current: {self.current} amps \n Anode: {self.cathode.type}'