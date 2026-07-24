from Units import *
import time
class Led():
    def __init__(self,voltage,current,endingConnection):
        self.voltage = voltage
        self.current = current
        self.voltageThreshold = [1.6,2.2]
        self.currentThreshold = [1 * MILLIAMP, 30 * MILLIAMP]
        self.brightness = ''
        self.brightnessVal = 0
        self.endingConnection = endingConnection
        self.type = 'LED'
    def getBrightness(self):
        if a:
            pass
    def inRange(self,val,ranges):
        if val >= ranges[0] and val <= ranges[1]:
            return True
        return False
    def willBreak(self):
        if self.inRange(self.current,self.currentThreshold) and self.inRange(self.voltage,self.voltageThreshold):
            return True
        return False
    def receiveValues(self,voltage = 0,current = 0):
        self.voltage = voltage
        self.current = current
        if self.willBreak():
            print(self.type,"BREAK")
            return
        self.passOnValues()
    def passOnValues(self):
        print(self.returnStats())
        time.sleep(1)
        self.endingConnection.receiveValues(voltage = self.voltage,current = self.current)
    def returnStats(self):
        return f'Type: {self.type} \n Current: {self.current} amps \n Voltage: {self.voltage} volts'