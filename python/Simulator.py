import time
class Simulator():
    def __init__(self,psu):
        self.psu = psu
        self.electronics = []
    def run(self):
        self.psu.receiveValues()