import time
class ParallelCircuit():
    def __init__(self,psu):
        self.psu = psu
        self.totalCurrent = 0
        self.effectiveResistance = []
        self.totalVoltage = psu.voltage
        self.type = 'PARALLEL'
    def calculateValues(self):
        s = set()
        cur = self.psu
        while True:
            if cur in s:
                break
            self.totalCurrent += cur.current
            self.effectiveResistance.append(cur.resistance)
            s.add(cur)
            cur = cur.endingConnection
        tmpRes = 0
        for x in self.effectiveResistance:
            if x > 0:
                tmpRes += 1 / x
        self.effectiveResistance = round(1 / (tmpRes),3)
        self.psu.current = round(self.totalVoltage / self.effectiveResistance,3)
        self.psu.circuitType = self.type
        print(f'Current: {self.totalCurrent} amps\nVoltage: {self.totalVoltage} volts\nResistance: {self.effectiveResistance} ohms')
        time.sleep(1)
    def run(self):
        self.psu.receiveValues()