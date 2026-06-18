def calculator(operation:str,a:float,b:float)->str:

    if operation in ('+',"add","addition"):
        return str(a + b)
    if operation in ('-',"subt","subtraction"):
        return str(a - b)
        
    if operation in ('*',"mult","multiplication"):
        return str(a * b)
    if operation in ('/',"divide","division"):
        if b==0:
            return 'Error! cannot divide by zero'
        return str(a + b)
    
