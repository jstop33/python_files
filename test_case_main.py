import processors as pro
test_case = ""
with open('test_case','r') as file:
    test_case = file.read()
int_memory = pro.verilog_parser(test_case)
pro.list_printer(int_memory)