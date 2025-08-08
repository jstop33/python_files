#assembler

import re 
import serial
import random 
from enum import Enum

class Op(Enum):
    R = 15
    ADI = 4
    ORI = 5
    LHI = 6
    LWD = 7
    SWD = 8
    BNE = 0
    BEQ = 1
    BGZ = 2
    BLZ = 3
    JMP = 9
    JAL = 10
class Func(Enum):
    ADD = 0
    SUB = 1
    AND = 2
    ORR = 3
    NOT = 4
    TCP = 5
    SHL = 6
    SHR = 7
    RWD = 27
    WWD = 28
    JPR = 25
    JRL = 26
    HLT = 29

def assembler(preprogram):
    program = preprogram.replace('$','')
    lines = program.splitlines()
    memory = []

    for line in lines:
        tokens = line.split()
        inst = 0
        if(len(tokens)!= 0):
            if(tokens[0]) in Func.__members__:
                #R instructions
                opcode = 15
                func_code = Func[tokens[0]].value
                rd = int(tokens[1])
                rs = int(tokens[2])
                rt = int(tokens[3])
                
                inst = (opcode << 12) | (rs << 10) | (rt << 8) | (rd << 6) | (func_code)
                        
            elif(tokens[0]) in Op.__members__:
                opcode = Op[tokens[0]]
                if ( 0 <= opcode.value  <= 3): 
                    #I instructions - branch
                    opcode = opcode.value
                    rs = int(tokens[1]) 
                    rt = int(tokens[2])            
                    immm = int(tokens[3])
                    inst =  (opcode << 12) | (rs << 10) | (rt << 8) | (immm)
                elif ( 4 <= opcode.value  <= 8):
                    opcode = opcode.value
                    rt = int(tokens[1])
                    rs = int(tokens[2])             
                    immm = int(tokens[3])
                    inst =  (opcode << 12) | (rs << 10) | (rt << 8) | (immm)
                else:
                    opcode_bin = opcode.value
                    target_addr_bin = int(tokens[1])
                    inst = (opcode_bin << 12) | (target_addr_bin)
            else:
                inst = int(tokens[0])
            memory.append(inst)
    return memory
    
def to_assem(memory):
    string_memory = []
    for val in memory:
        bits = bin(val)[2:]
        bits = bits.zfill(16)
        try:
            opcode = Op(int(bits[0:4],2))
            assem = ""
            rs = str(int(bits[4:6],2))
            rt = str(int(bits[6:8],2))
            rd = str(int(bits[8:10],2))
            imm = str(int(bits[8:16],2))
            target = str(int(bits[4:16],2))

            if opcode == Op.R:
                func_code = Func(int(bits[10:16],2))
                func_name = func_code.name
                assem = func_name + " $" + rd + " $" + rs + " $" + rt
            elif (opcode.value < 4):
                assem = func_name + " $" + rs + " $" + rt + " " + imm
            elif (opcode.value < 9):
                func_name = opcode.name
                assem = func_name + " $" + rt + " $" + rs + " " + imm
            else:
                func_name = opcode.name
                assem = func_name + " " + target
        except:
            assem = str(val)
        string_memory.append(assem)
    return string_memory

def hexstr_to_int(s):
    try:
        _, val = s.split("'")
        if val.startswith('h') or val.startswith('H'):
            val = val[1:]
        return int(val, 16)
    except Exception as e:
        print(f"Error converting '{s}': {e}")
        return None

def parse_memory_assignment(line):
    pattern = r'memory\[(.+?)\]\s*<=\s*(.+?);'
    match = re.match(pattern, line.strip())
    if match:
        index_str = match.group(1).strip()  # e.g. "16'h6"
        value_str = match.group(2).strip()  # e.g. "16'h0"
        index = hexstr_to_int(index_str)
        value = hexstr_to_int(value_str)
        return index, value
    else:
        return None, None
# Example usage:

def verilog_parser(verilog_mem):
    verilog_lines = verilog_mem.splitlines()
    memory = []
    for verilog_line in verilog_lines:
        idx, val = parse_memory_assignment(verilog_line)
        memory.append(val)
    return memory


def list_printer(list):
    for element in list:
        print(element)
def list_printer_hex(list):
    for element in list:
        print(hex(element).zfill(4))

def list_to_str(list):
    string = " "
    for element in list:
        string = string + " \n" + element
    return string

def to_signed(n):
   if n & (1 << (15)):
       return n - (1 << 16)
   return n
def to_unsigned(n):
   return n & ((1 << 16) - 1)







    

