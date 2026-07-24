class Ammeter():
    def __init__(self,name,endingConnection):
        self.name = name
        self.current = 0
        self.voltage = 0
        self.endingConnection = endingConnection
        self.type = 'AMMETER'
    def receiveValues(self,voltage = 0,current = 0):
        self.voltage = voltage
        self.current = current
        if self.willBreak():
            return
        self.passOnValues()
    def passOnValues(self):
        self.endingConnection.receiveValues(voltage = self.voltage,current = self.current)
    def returnStats(self):
        return f'Name: {self.name} \n Current: {self.current} \n Voltage: {self.voltage}'