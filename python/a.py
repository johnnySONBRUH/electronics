from Psu import Psu
from Resistor import Resistor
from Led import Led
from Simulator import Simulator
res2 = Resistor(0,0,700,'')
res = Resistor(0,0,500,'')
power = Psu(9,4.5,res2)
res.endingConnection = power
res2.endingConnection = res
sim = Simulator(power)
sim.run()