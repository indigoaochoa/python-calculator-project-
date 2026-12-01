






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
                

                self.choice = input ("to make calculation type 'yes' or type 'continue' to keep adding to equation : ")

                if self.choice == "yes":

                    break

                if self.choice == "continue":

                    while not self.choiceloop:

                        operationpick = input ("pick the next operator (+.-.,/,%): ")

                        self.operation.append(operationpick)

                        number = input("Enter next number for calculation: ")

                        self.numbersint = int(number)

                        self.number.append(self.numbersint)

                        self.choice = input ("to make calculation type 'yes' or type 'continue' to keep adding to equation : ")

                        if self.choice == "yes":

                            self.exitinput = True

                            break

                           


                                  
                            
                            
                       
                    
         
            for sn in range (len(self.number)):  

                self.parts.append(str(self.number[sn]))

                if sn < len(self.operation):

                    self.parts.append(self.operation[sn])

            print(" ".join(self.parts))
                            
            return self.number, self.operation
