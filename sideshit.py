#i made fucking megalovania motherfucker  (pin 10 > BL Switch / BR Switch > +Buzz / TR Switch > gnd / -Buzz > pin 2)
while True:
    if not button.value():
       while True:
            buzzer.duty_u16(5000)
            buzzer.freq(200)              #2
            sleep(0.2)                                                                                                                              #3
            buzzer.duty_u16(0)

            buzzer.duty_u16(0000)
            buzzer.freq(200)                #2
            buzzer.duty_u16(5000)
            sleep(0.2)

            buzzer.duty_u16(5000)           #9
            buzzer.freq(900)
            sleep(0.35)

            buzzer.freq(600)
            sleep(0.35)                     #6
            buzzer.duty_u16(0)
            sleep(0.25)

            buzzer.duty_u16(5000)
            buzzer.freq(700)
            sleep(0.2)                     #6
            buzzer.duty_u16(0)
            sleep(0.15)

            buzzer.duty_u16(5000)
            buzzer.freq(600)
            sleep(0.25)                     #6
            buzzer.duty_u16(0)
            sleep(0.1)

            buzzer.duty_u16(5000)
            buzzer.freq(500)
            sleep(0.3)                     #6
            buzzer.duty_u16(0)
            sleep(0.1)

            buzzer.duty_u16(5000)
            buzzer.freq(200)
            sleep(0.15)                     #6
            buzzer.duty_u16(0)                                                                                                                  #4
            sleep(0.05)

            buzzer.duty_u16(5000)
            buzzer.freq(400)
            sleep(0.15)                     #6
            buzzer.duty_u16(0)
            sleep(0.05)

            buzzer.duty_u16(5000)
            buzzer.freq(500)
            sleep(0.15)                     #6
            buzzer.duty_u16(0)
            sleep(0.05)











#servo
while True:
    servo.duty_u16(min)
    sleep(1)
    #servo.duty_u16(int(max/2))
    #sleep(2)
    servo.duty_u16(max)
    sleep(1)



#this is for the analog
while True: #3v to right pin / middle pin to 26 / left pin to g / - buzz to g /  + buzz to top left button / BR button to 16
    knob_value = knob.read_u16()
    print(knob_value)
    buzzer.duty_u16(50000)
    buzzer.freq(int(knob_value/20))
    


#i made fucking megalovania motherfucker  (pin 10 > BL Switch / BR Switch > +Buzz / TR Switch > gnd / -Buzz > pin 2)
while True:
    if not button.value():
       while True:
            buzzer.duty_u16(5000)
            buzzer.freq(200)              #2
            sleep(0.2)                                                                                                                              #3
            buzzer.duty_u16(0)

            buzzer.duty_u16(0000)
            buzzer.freq(200)                #2
            buzzer.duty_u16(5000)
            sleep(0.2)

            buzzer.duty_u16(5000)           #9
            buzzer.freq(900)
            sleep(0.35)

            buzzer.freq(600)
            sleep(0.35)                     #6
            buzzer.duty_u16(0)
            sleep(0.25)

            buzzer.duty_u16(5000)
            buzzer.freq(700)
            sleep(0.2)                     #6
            buzzer.duty_u16(0)
            sleep(0.15)

            buzzer.duty_u16(5000)
            buzzer.freq(600)
            sleep(0.25)                     #6
            buzzer.duty_u16(0)
            sleep(0.1)

            buzzer.duty_u16(5000)
            buzzer.freq(500)
            sleep(0.3)                     #6
            buzzer.duty_u16(0)
            sleep(0.1)

            buzzer.duty_u16(5000)
            buzzer.freq(200)
            sleep(0.15)                     #6
            buzzer.duty_u16(0)                                                                                                                  #4
            sleep(0.05)

            buzzer.duty_u16(5000)
            buzzer.freq(400)
            sleep(0.15)                     #6
            buzzer.duty_u16(0)
            sleep(0.05)

            buzzer.duty_u16(5000)
            buzzer.freq(500)
            sleep(0.15)                     #6
            buzzer.duty_u16(0)
            sleep(0.05)




while True:
    #count up, count down
    print(button.value())
    if not button.value():
        for duty_cycle in range (100, 1000, duty_step): 
            #print("Fuck")
            buzzer.freq(duty_cycle)
            buzzer.duty_u16(5000)
            print("fuck")
            sleep(0.25)
        for duty_cycle in range (1000, 100, -duty_step): 
            #print("Fuck")
            buzzer.freq(duty_cycle)
            buzzer.duty_u16(5000)
            print("shit")
            sleep(0.25)
    else:
        buzzer.duty_u16(0)

#press to make sound
while True:
    #buzzer.freq(500)
    #buzzer.duty_u16(1000)
    print(button.value())
    if not button.value():
        #print("Fuck")
        buzzer.freq(500)
        buzzer.duty_u16(5000)
        print("fuck")
        sleep(0.25)
    else:
        print("shit")
        buzzer.freq(100)
        buzzer.duty_u16(0)
        sleep(0.25)
        








#0-100, 100-0 LED

led_pwm = PWM(Pin(13))
duty_step = 129

frequency = 5000
led_pwm.freq(frequency)

while True:
    for duty_cycle in range(0, 65536, duty_step):
        led_pwm.duty_u16(duty_cycle)
        sleep(0.005)

    for duty_cycle in range (65536, 0, -duty_step):
        led_pwm.duty_u16(duty_cycle)
        sleep(0.005)



print("Starting Flash")

while True:
    led.on()
    sleep(0.1)
    led.off()
    sleep(0.5)
    led.on()
    sleep(0.1)
    led.off()
    sleep(1)

    led.on()
    sleep(0.5)
    led.off()
    sleep(0.5)
    led.on()
    sleep(0.5)
    led.off()
    sleep(1)

    led.on()
    sleep(0.1)
    led.off()
    sleep(0.5)
    led.on()
    sleep(0.5)
    led.off()
    sleep(0.5)
    led.on()
    sleep(0.1)
    led.off()
    sleep(1)

    led.on()
    sleep(0.1)
    led.off()
    sleep(0.5)
    led.on()
    sleep(0.5)
    led.off()
    sleep(1)

    led.on()
    sleep(0.5)
    led.off()
    sleep(0.5)
    led.on()
    sleep(0.1)
    led.off()
    sleep(1)