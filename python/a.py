from Psu import Psu
from Resistor import Resistor
from Led import Led
from ParallelCircuit import ParallelCircuit
from SeriesCircuit import SeriesCircuit
def parallel():
    res2 = Resistor(5,'')
    res = Resistor(7,'')
    power = Psu(9,0,res2)
    res.endingConnection = power
    res2.endingConnection = res
    sim = ParallelCircuit(power)
    sim.calculateValues()
    return sim
def series():
    res2 = Resistor(5,'')
    res = Resistor(7,'')
    power = Psu(9,0,res2)
    res.endingConnection = power
    res2.endingConnection = res
    sim = SeriesCircuit(power)
    sim.calculateValues()
    return sim
def a():
    res = Resistor(5,'')
    power = Psu(9,0,res)
    res.endingConnection = power
    sim = SeriesCircuit(power)
    sim.calculateValues()
    return sim
def ledSeries():
    res = Resistor(360,'')
    res2 = Resistor(360,'')
    led = Led('')
    psu = Psu(9,0,res)
    led.endingConnection = psu
    res.endingConnection = res2
    res2.endingConnection = led
    sim = SeriesCircuit(psu)
    sim.calculateValues()
    return sim
s = ledSeries()
s.run()