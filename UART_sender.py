import serial
import random 

ser = serial.Serial(
    port = '/dev/ttyUSB1',
    baudrate = 9600,
    parity = 'N',
    stopbits = 1,
    bytesize = 8
)

for i in range(57):
    ans = int.from_bytes(ser.read(1),"little",signed = False)
    print("ans",i+1,":", hex(ans))
