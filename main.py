from machine import Pin, PWM
from time import sleep

# -----------------------------
# Train Sensors (Push Buttons)
# -----------------------------
sensor1 = Pin(15, Pin.IN, Pin.PULL_UP)  # Train Arrival
sensor2 = Pin(14, Pin.IN, Pin.PULL_UP)  # Train Passed

# -----------------------------
# LEDs
# -----------------------------
red_led = Pin(17, Pin.OUT)
green_led = Pin(18, Pin.OUT)

# -----------------------------
# Buzzer
# -----------------------------
buzzer = Pin(19, Pin.OUT)

# -----------------------------
# Servo Motor
# -----------------------------
servo = PWM(Pin(16))
servo.freq(50)

# -----------------------------
# Function to Set Servo Angle
# -----------------------------
def set_angle(angle):
    duty = int((angle / 180) * 75 + 40)
    servo.duty_u16(duty * 100)

# -----------------------------
# Initial State
# -----------------------------
green_led.on()
red_led.off()
buzzer.off()

# Gate Open
set_angle(0)

print("Automatic Railway Crossing System Started")

# -----------------------------
# Main Loop
# -----------------------------
while True:

    # =================================
    # Train Approaching
    # =================================
    if sensor1.value() == 0:

        print("Train Approaching")

        # Warning ON
        green_led.off()
        red_led.on()
        buzzer.on()

        # Close Gate
        set_angle(90)

        sleep(2)

    # =================================
    # Train Passed
    # =================================
    if sensor2.value() == 0:

        print("Train Passed")

        # Warning OFF
        red_led.off()
        buzzer.off()
        green_led.on()

        # Open Gate
        set_angle(0)

        sleep(2)

    sleep(0.1)