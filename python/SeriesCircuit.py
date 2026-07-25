import time
class SeriesCircuit():
    def __init__(self,psu):
        self.psu = psu
        self.totalCurrent = 0
        self.effectiveResistance = 0
        self.totalVoltage = 0
        self.type = 'SERIES'
    def calculateValues(self):
        s = set()
        cur = self.psu
        while True:
            if cur in s:
                break
            self.totalVoltage += cur.voltage
            self.effectiveResistance += cur.resistance
            s.add(cur)
            cur = cur.endingConnection
        self.totalCurrent = round(self.totalVoltage / self.effectiveResistance,3)
        self.psu.current = round(self.totalVoltage / self.effectiveResistance,3)
        self.psu.circuitType = self.type
        print(f'Current: {self.totalCurrent} amps\nVoltage: {self.totalVoltage} volts\nResistance: {self.effectiveResistance} ohms')
        time.sleep(1)
    def run(self):
        self.psu.receiveValues()