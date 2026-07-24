import math
from Units import *
import time
class Resistor():
    def __init__(self,current,voltage,resistance,endingConnection):
        self.resistance = resistance
        self.current = current
        self.voltage = voltage
        self.currentThreshold = [0,500 * MILLIAMP]
        self.voltageThreshold = [0,500 * MILLIAMP * self.resistance]
        self.connections = []
        self.type = 'RESISTOR'
        self.endingConnection = endingConnection
    def receiveValues(self,voltage = 0,current = 0):
        print(voltage,current,self.resistance,'brl')
        self.current = voltage / self.resistance
        self.voltage = self.current * self.resistance
        if self.willBreak():
            print(self.type,"BREAK")
            return
        self.passOnValues()
    def inRange(self,val,ranges):
        if val >= ranges[0] and val <= ranges[1]:
            return True
        return False
    def willBreak(self):
        if not self.inRange(self.current,self.currentThreshold) or not self.inRange(self.voltage,self.voltageThreshold):
            return True
        return False
    def passOnValues(self):
        print(self.returnStats())
        time.sleep(1)
        self.endingConnection.receiveValues(voltage = self.voltage,current = self.current)
    def returnStats(self):
        return f'Type: {self.type} \n Current: {self.current} amps \n Voltage: {self.voltage} volts \n Resistance: {self.resistance} ohms'