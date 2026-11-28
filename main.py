






class userinput():
    def __init__ (self):
        self.number = []
        self.operation = []
        self.runcalc = False
        self.exitinput = False
    def getinput(self):
            while not self.exitinput:

               if not self.number:
                number = input("Enter number for calculation or x to quit: ")
                if self.number == "x":
                    self.exitinput = True
                self.numbersint = int(number)
                self.number.append(self.numbersint)
                if self.number == "x":
                    self.exitinput = True
                    break
                
                number = input("Enter the next number for calculation or x to quit: ")
                if self.number == "x":
                    self.exitinput = True
                    break 
                self.numbersint = int(number)
                self.number.append(self.numbersint)

                operationpick = input ("pick an operator (+.-.,/,%): ")
                self.operation.append(operationpick)
                 
                self.choice = input ("if you'd like to make the calculation type 'yes' if you would like to coninue adding to operation type 'contunue': ")
                if self.choice == "yes":
                    self.runcalc = True
                    break
                   
                 
                return self.number, self.operation

