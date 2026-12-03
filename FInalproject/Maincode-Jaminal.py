symbol = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z","a", 
          "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z", "0", "1", 
          "2", "3", "4", "5", "6", "7", "8", "9","_"]    
labeldictionary={}
labelwithcolon = []
labelnocolon = []
instructiondictionary = {}
inputlist = []
operation = ""
status = ""
copiedinput = []
firstletter = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z","a", 
          "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
steplimit = 1
integer = ["1","2","3","4","5","6","7","8","9","0"]
linedictionary={}

class groupcommand:
    def __init__(self):
        self.labelindicator = ""
        self.temporarylist = []
        self.textfile = open("source.txt","r")
        self.textfile1 = open("source.txt","r")
        self.counter =0 
        self.counter1 =0
        
    def  groupmethod(self):
        for x, y in enumerate(self.textfile, start=1):
            i = y.strip().split()
            
            if len(i) == 0:
                        continue
                
            self.counter += 1     
            if len(i) >=2:
                self.labelindicator = str(i[0])
                if self.labelindicator.endswith(":") :
                        labelnocolon.append(self.labelindicator.replace(":",""))
                        labelwithcolon.append(self.labelindicator)
                        self.temporarylist.append(self.counter)
                        labeldictionary[self.labelindicator] = self.temporarylist.copy()
                        linedictionary[self.labelindicator] = x 
                        self.temporarylist.clear()
                        
            
    def filereading(self):
        for x, y in enumerate(self.textfile1, start=1):
            
                q = y.strip().split()
                
                if len(q) == 0:
                        continue
                
                self.counter1 +=1 
                
                instructiondictionary[self.counter1] = q
                linedictionary[self.counter1] = x 
                
                a =  instructiondictionary [self.counter1]
                
                if len(a) >=2:
                        if str(a[0]).endswith(":"):
                                a.pop(0)
                                
class errorchecker:
        def __init__(self):
             self.file =  open("source.txt","r")
             self.file1 =  open("source.txt","r") 
             self.counterforempty = 0
             self.temporarylist = [] 
             
             # Empty Program
        def rejectemptyprogramchecker(self):
                for x in self.file:
                        if x.isspace():
                                continue
                        else:
                                self.counterforempty +=1; 
                                      
                if self.counterforempty ==0:
                        print("The text file is empty which is invalid")
                        exit()
                        
                   #duplicate label and the label have no command afterward
        def duplicatelabel_invalidformat(self):
            
                 for  x ,y in enumerate(self.file1, start =1) :
                        i = y.strip().split() 

                        if len(i) == 0:
                                continue
                        
                        if len(i) >= 2:
                                labelstring = str(i[0])
                                if labelstring.endswith(":"):
                                        self.temporarylist.append(labelstring)
                                        if self.temporarylist.count(labelstring) >= 2:
                                                print(f"the label {labelstring} is duplicate label in the line {x}")   
                                                exit()
                        
                        if len(i) == 1:
                                labelstring2 = str(i[0])
                                if labelstring2.endswith(":"):      
                                        print(f"The label {labelstring2} have no command afterward. which is an invalid format of label in the line {x}")        
                                        exit()
                                       
        def validlabel(self):
            for x in labelnocolon:# if the first letter of the label is valid
                m = x[:1]    
                if m not in firstletter:
                        p = x + ":"
                        l = labeldictionary[p]
                        a = l[0]        
                        print(f"The label {x} has invalid first letter symbol in the line {a}")
                        exit()
                        
                n = x[1:]
                for y in n: # second to last of the label is valid
                        if y not in symbol:
                                p = x + ":"
                                l = labeldictionary[p]
                                a = l[0]        
                                print(f"The label {x} has invalid symbol on the second letter to the end in the line {a}")
                                exit()
                                
            for i in labelwithcolon: 
                m = str(i[:-1])
                k = m[1:]
                if m.endswith(":"):# to see if the end of the label has two or more colon
                    w = labeldictionary[i]
                    d = w[0]    
                    print(f"label {i} has two or more colon at the end in the line {linedictionary[d]}")  
                    exit()
                
                for s in k:  
                        if s not in symbol:# to if in the second to end of label has colon
                                w = labeldictionary[i]
                                d = w[0] 
                                print(f"label {i} has a colon at the second to the end of the label in the line {linedictionary[d]}") 
                                exit()
                                      
        def syntaxchecker(self):
            for x, y in instructiondictionary.items():
                
                if y[0] in ["LEFT","RIGHT","HALT"]  and len(y) ==1:
                    continue
                
                elif y[0] not in ["LEFT","RIGHT","HALT"]  and len(y) ==1:           
                     print(f"the Instruction {str(y[0])} is invalid in the line {linedictionary[x]} ") 
                     exit()
                     
                elif len(y) >=6:
                        print (f"The Instruction {y} has 6 or more word on the line. which is invalid in turing machine in the line {linedictionary[x]}")
                        exit()
                
                elif   str(y[0]) in ["GOTO"] and len(y) ==2:        
                        if y[1]  not in  labelnocolon:
                                print(f" the label {y[1]} is  invalid due to not having any label with this name in the program in the line {linedictionary[x]}")
                                exit()
                   
                elif   str(y[0]) in ["WRITE"] and len(y) ==2:                      
                        if y[1]  not in  symbol:
                                print(f" the symbol {y[1]} is invalid due to having no such symbol in the valid list in the line {linedictionary[x]}")
                                exit()
                                
                elif   str(y[0]) in ["IF"] and len(y)==4: 
                        if  str(y[2]) in  ["GOTO"]:
                                if y[1]  not in symbol :
                                        print(f" the symbol {y[1]} is invalid due to having no such symbol in the valid list in the line {linedictionary[x]}")
                                        exit()
                                
                                if y[3]  not in  labelnocolon:
                                        print(f" the label  {y[3]} is invalid due to not having any label with this name in the program  in the line {linedictionary[x]}")
                                        exit()
                                        
                        else:
                                print(f"the Instruction {y[2]} is invalid needing a goto in IF in the line {linedictionary[x]}")
                                exit()
                                
                else:
                    print(f"the instruction {str(y)} is invalid in line {linedictionary[x]} ")
                    exit()
                    
class turingmachine:
    def __init__(self):
        self.pointer = 0
        self.i = 1
        self.list = []
        self.arrow = "↑"
        self.stepcount = 0
        
    def finitestatecontrol(self):  
        global status
        global steplimit
                
        while self.i <= len(instructiondictionary):
                
            y = instructiondictionary[self.i]
        
            if self.stepcount >= steplimit:
                status = "LIMIT REACHED"
                print(f"Status: {status}") 
                print(f"Limit Reach for {steplimit} step ")
                print(f"Total Steps: {self.stepcount}")
                print(f"Head Index: {self.pointer}")
                
                self.list = [" "] * len(inputlist)
                self.list[self.pointer] = self.arrow
                indices = [str(i) for i in range(0, len(inputlist))]
                
                
                print(f"Cell indices: {indices}")
                print(f"Tape  Window: {inputlist}") 
                print(f"Head  Marker: {self.list}")
                input("press enter to proceed:")
                
                return self.fouroperation()
        
            if   str(y[0])  in ["LEFT"] :
                    self.stepcount +=1
                    self.pointer -=1  
                    
                    if  self.pointer < 0:
                            self.pointer = 0    
                               
                    self.i +=1
                                            
                
                    if operation  == "1":
                        self.statusfortape()    
                        return self.fouroperation()
                
            elif    str(y[0])  in ["RIGHT"] :
                    self.stepcount +=1
                    self.pointer +=1
                    
                    if self.pointer >= len(inputlist):
                            inputlist.append("_")
                            
                    self.i +=1
                        
                    if operation  == "1":
                        self.statusfortape()    
                        return self.fouroperation()
                    
                 
            elif  str(y[0])  in ["HALT"] :
                    self.stepcount +=1      
                    status = "HALTED"
                    print(f"Status: {status}") 
                    print(f"Total Steps: {self.stepcount}")
                    print(f"Head Index: {self.pointer}")
                    self.list = [" "] * len(inputlist)
                    self.list[self.pointer] = self.arrow
                    
                    indices = [str(i) for i in range(0, len(inputlist))]
                    
                    print(f"Cell indices: {indices}")
                    print(f"Tape  Window: {inputlist}") 
                    print(f"Head  Marker: {self.list}")
                    
                    return self.fouroperation()
  
            elif str(y[0])  in ["WRITE"]   and y[1] in symbol:
                    self.stepcount +=1
                    inputlist[self.pointer] = y[1]
                    self.i +=1
                       
                    if operation  == "1":
                        return self.fouroperation()
                
            elif   str(y[0])  in ["GOTO"]  and y[1] in labelnocolon:
                    self.stepcount +=1
                    o = str(y[1])
                    p = o + ":"
                    l = labeldictionary[p]
                    self.i = l[0] 
                                        
                    if operation  == "1":
                        self.statusfortape()  
                        return self.fouroperation()
                
            elif  str(y[0])  in ["IF"]   and y[1] in symbol and  str(y[2])  in ["GOTO"]  and  y[3] in labelnocolon:
                    self.stepcount +=1
                    if  y[1]  == inputlist[self.pointer]:
                            if y[3] in labelnocolon:
                                    o = str(y[3])
                                    p = o + ":"
                                    l = labeldictionary[p]
                                    self.i = l[0] 
                                    
                                    if operation  == "1":
                                        self.statusfortape() 
                                        return self.fouroperation()
                                
                    else:
                        self.i +=1
                        if operation  == "1":
                                self.statusfortape()
                                return self.fouroperation()
                        
        status = "ERROR"
        print(f"Status: {status}")
        print("Falling past the final instruction without executing HALT is a runtime error ") 
        print(f"Total Steps: {self.stepcount}")
        print(f"Head Index: {self.pointer}")
        
        self.list = [" "] * len(inputlist)
        self.list[self.pointer] = self.arrow
        indices = [str(i) for i in range(0, len(inputlist))]

        print(f"Cell Indices: {indices}")
        print(f"Tape  Window: {inputlist}") 
        print(f"Head  Marker: {self.list}")
        input("press enter to proceed:")
        
        return self.fouroperation()
        
    def statusfortape(self):
        print(f"Total steps: {self.stepcount}")
        print(f"Head Index: {self.pointer}")
        self.list = [" "] * len(inputlist)
        self.list[self.pointer] = self.arrow
        
        indices = [str(i) for i in range(0, len(inputlist))]
        
        print(f"Cell Indices: {indices}")
        print(f"Tape  Window: {inputlist}")
        print(f"Head  Marker: {self.list}")
        
        if self.i  <= len(instructiondictionary):
                print(f"Next Instructions: { instructiondictionary[self.i ]}")
    
    def fouroperation(self):
        global inputlist    
        global operation
        global status
        print("Choose the four operation: \n 1.Step \n 2.Run \n 3.Reset \n 4.Exit")
        
        choice = str(input("Type the number here of your chosen operation: "))
        
        if choice =="1":
                
                if status in ["ERROR","HALTED","LIMIT REACH"]:
                        print("Reject: Reset Required")
                        input("press enter to continue:")
                        return self.fouroperation()
                
                else:         
                        operation = "1"
                        return self.finitestatecontrol()
                
        elif choice == "2": 
                
                if status in ["ERROR","HALTED","LIMIT REACH"]:
                        print("Reject: Reset Required")
                        input("press enter to continue:")
                        return self.fouroperation() 
                else:      
                        operation = "2"   
                        return self.finitestatecontrol()
        
        elif choice == "3":   
                status = ""           
                inputlist = copiedinput.copy()
                self.pointer = 0
                self.i = 1
                self.stepcount = 0
                print(f"Reset Sucessful: Initial tape restored")
                print(inputlist)
                
                return self.fouroperation()
        
        elif choice == "4":
                print("Program exiting")
                exit()       
        else:
              return self.fouroperation()
    
    def initialoperation(self):  
        global operation
        global status
        
        # Operation when starting the program
        print(f"Total Steps: {self.stepcount}")
        print(f"Head Index: {self.pointer}")
        self.list = [" "] * len(inputlist)
        self.list[self.pointer] = self.arrow
        indices = [str(i) for i in range(0, len(inputlist))]
        
        print(f"Initial Tape:")
        print(f"Cell Indices: {indices}")
        print(f"Tape  Window: {inputlist}") 
        print(f"Head  Marker: {self.list}")
        
        input("press enter to continue:")
        print("Choose the three operation: \n 1.Step \n 2.Run \n 3.Exit ")
        
        choice = input("Type the number here of your chosen operation: ")
        print("Status: Ready")

        if choice =="1":
                operation = "1"
                status = "Running"
                
                print(f"Next Instructions: { instructiondictionary[self.i ]}")
                
                print(f"status: {status}")
                
                return self.finitestatecontrol()
        
        elif choice == "2": 
                operation = "2"
                status = "Running"
                
                print(f"Next Instructions: { instructiondictionary[self.i ]}")
                
                print(f"status: {status}")
                
                return self.finitestatecontrol()
        
        elif choice == "3":
                print("Program exiting")
                exit()
        else:
                return self.initialoperation()
              
class inputs:
   def __init__(self):
        pass

   def userinput1(self):
        global copiedinput
        global steplimit
        
        # Input for positive steplimit
        print(f"Choose operation in the positive steplimit: \n 1. Custom \n 2. Default")
        
        choice = str(input("Type the number here of your chosen operation: "))
        
        if choice ==  "1":
            custom = str(input("Give positive steplimit number:"))
            for x in custom:
                if x not in integer:
                    print(f"The input {custom} is not an valid positive number")
                    exit()
                    
            if len(custom) == 0:
                print(f"The input {custom} is empty ")
                exit()
                            
            steplimit = int(custom)
            
        elif choice == "2":
             steplimit =  10000
             
        else:
            return self.userinput1()
           
        if steplimit <= 0:
                print(f"The input {steplimit} is not an valid positive number")
                exit()
        
        #User input for initial tape
        userinput= str(input('What the initial tape:'))
        copiedinput = inputlist.copy()
        
        if len(userinput) == 0:
             inputlist.extend("_")
             copiedinput = inputlist.copy()
             print(inputlist)
             return
    
        for l in userinput:
                if  l.isspace() :
                        print(f"There whitespace on the input {userinput}") 
                        exit()
                        
                inputlist.extend(l)  
                copiedinput = inputlist.copy()
                       
if __name__ == "__main__": 
        #Class
        errorcheckers= errorchecker()
        userinputs = inputs()
        groupobject = groupcommand()
        turingmachineobject = turingmachine()
        
        # Method
        groupobject.groupmethod()
        groupobject.filereading()
        
        errorcheckers.rejectemptyprogramchecker()
        errorcheckers.duplicatelabel_invalidformat()
        
        errorcheckers.validlabel()
        
        errorcheckers.syntaxchecker()

        userinputs.userinput1()
        turingmachineobject.initialoperation()
        
       