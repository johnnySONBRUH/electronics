import time
class Simulator():
    def __init__(self,psu):
        self.psu = psu
        self.electronics = []
        self.totalCurrent = 0
        self.effectiveResistance = 0
        self.totalVoltage = 0
    def run(self):
        self.psu.receiveValues()