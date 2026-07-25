import time
class Psu():
    def __init__(self,voltage,resistance,cathode):
        self.voltage = voltage
        self.current = 0
        self.endingConnection = cathode
        self.resistance = resistance
        self.type = 'PSU'
        self.circuitType = ''
    def receiveValues(self,voltage = 0,current = 0,circuitType = ''):
        self.passOnValues()
    def passOnValues(self):
        print(self.returnStats())
        time.sleep(1)
        self.endingConnection.receiveValues(voltage = self.voltage,current = self.current,circuitType=self.circuitType)
    def returnStats(self):
        return f'Type: {self.type} \n Voltage: {self.voltage} volts \n Current: {self.current} amps \n Anode: {self.endingConnection.type}'