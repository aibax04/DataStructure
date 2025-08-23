class stack :
    def __init__ (self):
        self.stack = []

    def push(self,x):
        self.stack.append(x)
    
    def pop(self):
        if not self.stack:
            return -1
        return self.stack.pop()
    
def implementstack(oper):
    s = stack()
    i = 0 
    result = []
    while i < len(oper):
        if oper[i] == 1 :
            s.push(oper[i+1])
            i += 1
        elif oper[i] == 2 :
            result.append(s.pop())
            i += 1
        else :
            i += 1
    return result

oper = [1, 2, 1, 3, 2, 1, 4, 2] 
print(result := implementstack(oper))
    
