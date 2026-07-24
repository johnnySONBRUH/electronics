class Wire():
    def __init__(self,power,startingConnection,endingConnection,name):
        self.startingConnection = startingConnection
        self.endingConnection = endingConnection
        self.name = name
        self.voltage = 0
        self.current = 0
    def receiveValues(self,voltage = 0,current = 0):
        self.voltage = voltage
        self.current = current
        self.passOnValues()
    def passOnValues(self):
        self.endingConnection.receiveValues(voltage = self.voltage,current = self.current)
    def returnStats(self):
        return f'Name: {self.name} \n Starting connection: {self.startingConnection} \n Ending connection: {self.endingConnection}'