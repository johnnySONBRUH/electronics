from Units import *
import time
class Led():
    def __init__(self,endingConnection):
        self.voltage = 0
        self.current = 0
        self.resistance = 0
        self.voltageRange = [1.8,5]
        self.currentRange = [1 * MILLIAMP, 20 * MILLIAMP]
        self.brightness = ''
        self.circuitType = ''
        self.endingConnection = endingConnection
        self.type = 'LED'
    def getBrightness(self):
        if self.current >= self.currentRange[0]:
            mid = sum(self.currentRange) / 2
            if self.current < mid:
                return 'DIM'
            elif self.current == mid:
                return 'MEDIUM'
            elif self.current > mid:
                return 'BRIGHT'
        else:
            return 'NOT ENOUGH CURRENT'
    def inRange(self,val,ranges):
        if val >= ranges[0] and val <= ranges[1]:
            return True
        return False
    def willBreak(self):
        print(self.current,self.currentRange)
        print(self.voltage,self.voltageRange)
        if not self.inRange(self.current,self.currentRange) or not self.inRange(self.voltage,self.voltageRange):
            return True
        return False
    def receiveValues(self,voltage = 0,current = 0,circuitType = ''):
        self.circuitType = circuitType
        self.current = round(current,3)
        self.voltage = round(voltage,3)
        self.brightness = self.getBrightness()
        if self.willBreak():
            print(f'{self.type} BROKEN.')
            return
        self.passOnValues()
    def passOnValues(self):
        print(self.returnStats())
        time.sleep(1)
        self.endingConnection.receiveValues(voltage = self.voltage,current = self.current,circuitType = self.circuitType)
    def returnStats(self):
        return f'Type: {self.type}\nCurrent: {self.current} amps\nVoltage: {self.voltage} volts\nBrightness: {self.brightness}'