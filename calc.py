import operator  
from main import userinput
ops = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv,
        '%': operator.mod
        }
resultoperation = []
calc = True








class useroperation(userinput):
    def __init__ (self):
        super().__init__()
        self.resultoperation = []
       
    def usearray (self, number_list, operation_list):
        self.number_list = number_list
        self.operation_list = operation_list
    def performcalc(self):
        numbers = self.number_list.number
        while calc :
            for n in range (len(numbers):
           
                for o in range (len(self.opertion)):


                    if operation[o] == "+":


                        self.result = ops['+'](numbers[n], numbers[n - 1])


                    elif operation[o] == "-":


                        self.result = ops['-'](numbers[n], numbers[n - 1])


                    elif operation[o] == "*":


                        self.result = ops['*'](numbers[n], numbers[n - 1])


                    elif operation[o] == "/":


                        self.result = ops['/'](numbers[n], numbers[n - 1])


                    elif operation[o] == "%":


                        self.result = ops['%'](numbers[n], numbers[n - 1])
                    n = n - 1
                    o = o - 1
                    self.resultoperation.append(self.result)
                    print (self.result)
