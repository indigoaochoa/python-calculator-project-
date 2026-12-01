






class userinput():
    def __init__ (self):

        self.number = []

        self.operation = []

        self.parts = []

        self.runcalc = False

        self.exitinput = False

        self.choiceloop = False

    def getinput(self):
            
            while not self.exitinput:


                number = input("Enter number for calculation or x to quit: ")

                if number == "x":

                    break

                self.numbersint = int(number)

                self.number.append(self.numbersint)

                operationpick = input ("pick an operator (+.-.,/,%): ")

                self.operation.append(operationpick)


                number = input("Enter the next number for calculation: ")

                self.numbersint = int(number)

                self.number.append(self.numbersint)
                

                self.choice = input ("if you'd like to make the calculation type 'yes' if you would like to continue adding to operation type 'continue': ")

                if self.choice == "yes":

                    

                    break

                if self.choice == "continue":

                    while not self.choiceloop:

                        operationpick = input ("pick the next operator (+.-.,/,%): ")

                        self.operation.append(operationpick)

                        number = input("Enter next number for calculation: ")

                        self.numbersint = int(number)

                        self.number.append(self.numbersint)

                        operationpick = input ("pick an operator (+.-.,/,%): ")

                        self.operation.append(operationpick)
                        
                        number = input("Enter next number for calculation: ")

                        self.numbersint = int(number)

                        self.number.append(self.numbersint)

                        self.choiceloop = input ("if you'd like to make the calculation type 'yes' if you would like to continue adding to operation type 'continue': ")

                        if self.choiceloop == "yes":
                            self.exitinput = True
                            break

                        if self.choiceloop == "continue":

                            for sn in range (len(self.number)):

                                self.parts.append(str(self.number[sn]))

                                self.parts.append(self.operation[sn])

                            print(" ".join(self.parts))



                                  
                            
                            
                       
                    
         
            for sn in range (len(self.number)):  

                self.parts.append(str(self.number[sn]))

                if sn < len(self.operation):

                    self.parts.append(self.operation[sn])

            print(" ".join(self.parts))
                            
            return self.number, self.operation
