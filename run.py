from main import userinput
from modulecalc import calculation_run



runcalc = calculation_run()
runcalc.getinput()
runcalc.docalc()


class finale(calculation_run):
    def __init__(self):

        super().__init__()


        for sn in range (len(self.number)):  

            self.parts.append(str(self.number[sn]))

            if sn < len(self.operation):

                self.parts.append(self.operation[sn])

        print(" ".join(self.parts))
        

print (f"= {runcalc.result}")









