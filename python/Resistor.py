import math
from Units import *
import time
class Resistor():
    def __init__(self,resistance,endingConnection):
        self.resistance = resistance
        self.current = 0
        self.voltage = 0
        self.connections = []
        self.type = 'RESISTOR'
        self.circuitType = ''
        self.endingConnection = endingConnection
    def receiveValues(self,voltage = 0,current = 0,circuitType = ''):
        self.circuitType = circuitType
        if circuitType == 'SERIES':
            self.current = round(current,3)
            self.voltage = round(self.current * self.resistance,3)
        else:
            self.current = round(voltage / self.resistance,3)
            self.voltage = round(voltage,3)
        self.passOnValues()
    def inRange(self,val,ranges):
        if val >= ranges[0] and val <= ranges[1]:
            return True
        return False
    def passOnValues(self):
        print(self.returnStats())
        time.sleep(1)
        self.endingConnection.receiveValues(voltage = self.voltage,current = self.current,circuitType = self.circuitType)
    def returnStats(self):
        return f'Type: {self.type} \n Current: {self.current} amps \n Voltage: {self.voltage} volts \n Resistance: {self.resistance} ohms'