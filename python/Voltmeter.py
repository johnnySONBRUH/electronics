class Voltmeter():
    def __init__(self,name,power,endingConnection):
        self.name = name
        self.power = power
        self.voltage = 0
        self.current = 0
        self.endingConnection = endingConnection
        self.type = 'VOLTMETER'
    def receiveValues(self,voltage = 0,current = 0):
        self.voltage = (self.current * self.resistance)
        self.current = current
        self.passOnValues()
    def passOnValues(self):
        self.endingConnection.receiveValues(voltage = self.voltage,current = self.current)
    def returnStats(self):
        return f'Name: {self.name} \n Current: {self.current} \n Voltage: {self.voltage}'