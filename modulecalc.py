import operator
ops = {'+': operator.add,'-': operator.sub,'*': operator.mul,'/': operator.truediv,'%': operator.mod}









from main import userinput

class calculation_run(userinput):
    def __init__(self):

        super().__init__()
   
    def docalc(self):
            
            self.opscounter = 0

            self.counter = 0

            if self.operation[0] == "+":

                self.result = ops['+'](self.number[0],self.number[0 + 1])

            elif self.operation[0] == "-":

                self.result = ops['-'](self.number[0],self.number[0 + 1])

            elif self.operation[0] == "*":

                self.result = ops['*'](self.number[0],self.number[0 + 1])

            elif self.operation[0] == "/":

                self.result = ops['/'](self.number[0],self.number[0 + 1])

            elif self.operation[0] == "%":

                self.result = ops['%'](self.number[0],self.number[0 + 1])

            if len(self.number) >= 3:

                
                

                for num in range (1, len(self.operation)):

                    
                 
                    if self.operation[num] == "+":

                        self.result = ops['+'](self.result,self.number[num + 1])

                    elif self.operation[num] == "-":

                        self.result = ops['-'](self.result,self.number[num + 1])

                    elif self.operation[num] == "*":

                        self.result = ops['*'](self.result,self.number[num + 1])

                    elif self.operation[num] == "/":

                        self.result = ops['/'](self.result,self.number[num + 1])

                    elif self.operation[num] == "%":

                        self.result = ops['%'](self.result,self.number[num + 1])

                    self.counter + 1

                    

                    
                    
                    

                    if len(self.number) == self.counter:

                        return (self.result)
            else:
                return (self.result)
            
                    
            


        
