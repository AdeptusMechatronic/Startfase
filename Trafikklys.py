from gpiozero import TrafficLights
from time import sleep

"""
Start program
Definer innganger og utganger
"""
lights1 = TrafficLights(2, 3, 4)     # Trafikklys for øst-vest         
lights2 = TrafficLights(17, 27, 22)  # Trafikklys for nord-sør

lights1.green.on() # Grønn øst-vest
lights2.red.on()   # nord-sør er rød når øst-vest er grønn

while True:
    sleep(10)
    lights1.green.off() 
    lights1.amber.on()
    sleep(1)
    lights1.amber.off()
    lights1.red.on() # rødt lys øst-vest
    sleep(5)
    lights2.amber.on()
    sleep(1)
    lights2.green.on() # grønt lys nord-sør
    lights2.amber.off()
    lights2.red.off()
    sleep(10)
    lights2.green.off() 
    lights2.amber.on()
    sleep(1)
    lights2.amber.off()
    lights2.red.on() # rødt lys nord-sør
    sleep(5)
    lights1.amber.on()
    sleep(1)
    lights1.green.on() # Grønt lys øst-vest
    lights1.amber.off()
    lights1.red.off()
    sleep(10)
    