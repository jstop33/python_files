import processors as pro
import serial
ser = serial.Serial(
    port = '/dev/ttyUSB1',
    baudrate = 9600,
    parity = 'N',
    stopbits = 1,
    bytesize = 8
)

def serial_send(ser1,memory):
    length = len(memory)
    ser1.write(length.to_bytes(2, byteorder = 'little', signed = False))
    for val in memory:
        ser1.write(val.to_bytes(2, byteorder = 'little',signed = False))
def serial_read(ser1, length):
    for i in range(length):
        receive = int.from_bytes(ser1.read(2),'little', signed = False)
        print(receive)
        
DMA_memory = """ 
LHI $0 $0 1
LWD $1 $0 32
BGZ $1 $0 1
JMP 1
LWD $1 $0 33
BGZ $1 $0 1
JMP 4
LWD $2 $0 0
LWD $3 $0 1
ADD $0 $2 $3
WWD $0 $0 $0
HLT $0 $0 $0
"""

DMA_memory_list = pro.assembler(DMA_memory)
serial_send(ser,DMA_memory_list)
DMA_data = []
DMA_data.append(int(input("DMA data1: ")))
DMA_data.append(int(input("DMA data2: ")))
serial_send(ser, DMA_data)
serial_read(ser, 1)