import processors as pro
"""
test_case = ""
with open('test_case','r') as file:
    test_case = file.read()
int_memory = pro.verilog_parser(test_case)
print("------------------")
pro.list_printer(int_memory)


string_memory = pro.to_assem(int_memory)
print("------------------")
pro.list_printer(string_memory)


test_case_assem = pro.list_to_str(string_memory)
int_memory_again = pro.assembler(test_case_assem)


print("------------------")
pro.list_printer(int_memory_again)
"""

DMA_memory1 = """ 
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

DMA_memory2 = """ 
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

DMA_memory3 = """ 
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
LHI $1 $0 0
SWD $0 $1 60
LWD $0 $1 60
WWD $0 $0 0
HLT $0 $0 $0
"""
DMA_memory_list = pro.assembler(DMA_memory3)
print("------------------")
pro.list_printer_hex(DMA_memory_list)