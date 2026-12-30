# platfrom check , test cases
#test case yet to be done
import json
import sys
import time
from machine import Pin, PWM

PIN = 18
FREQ = 38000
DUTY = 21845  # 33%

class Platform:
    @staticmethod
    def check()->bool:
        if sys.maxsize>2**32:
            print("Using framework for 64 bit architecture")
            return True
        elif sys.maxsize<2**32:
            print("using framework for 32 bit architecture")
            return False
        else:
            raise ValueError("unsupported architecture")

def send_signal(pwm , durations ):    #AI
    deadline = time.ticks_us()
    for i, duration in enumerate(durations):
        pwm.duty_u16(DUTY if i % 2 == 0 else 0)
        # absolute deadlines, so small delays don't add up over the frame
        deadline = time.ticks_add(deadline, duration)
        while time.ticks_diff(deadline, time.ticks_us()) > 0:
            pass
    pwm.duty_u16(0)


def nec_duration(addr, cmd, standard_protocol = True ):    #AI
    """Times in microseconds, alternating carrier on / off, starting with on."""
    if standard_protocl and addr <= 0xFF:  # standard NEC: address + inverse
        addr |= (addr ^ 0xFF) << 8
    bits = addr | (cmd << 16) | ((cmd ^ 0xFF) << 24)
    durations = [9000, 4500]  # header
    for i in range(32):  # least significant bit first
        durations.append(562)
        durations.append(1687 if (bits >> i) & 1 else 562)
    durations.append(562)  # stop mark
    return durations



def load_code(path):
    try:
        with open(path) as file:
            return json.load(file )
    except(OSError, ValueError):
        print("unable to load file ")
        return {}

def arch_64():
    ...

def arch_32():
    file_load= input("Enter the file to load: ").strip()
    code= load_code(file_load)
    if not code:
        raise ValueError("could not load json file")
    pwm= PWM(Pin(PIN), freq= FREQ, duty_u16=0)        #creating pwm object using PWM class
    try:
        while True:
            print(f"Saved buttons: {code}")
            send = input("Enter which button to send press q to quit ").strip()
            if send=="q":
                break
            if send not in code:
                print("button not found")
                continue
            addr, cmd= code[send]
            send_signal(pwm, nec_duration(addr, cmd))
            print(f"The button {send} has been sent ")

    finally:
        pwm.duty_u16(0)
        pwm.deinit()    #to stop output


def main():
    current_arch=Platform.check()
    if current_arch:
        arch_64()
    else:
        arch_32()

if __name__=='__main__':
    main()


