class Solutions():
    def hcf(self, a, b):
        i = 1 
        if a > b :
            for i in range (1, a+1):
                if a % i == 0 and b % i == 0:
                    hcf = i
            
        else:
            for i in range (1, b+1):
                if a % i == 0 and b % i == 0:
                    hcf = i
            

        lcm = int((a*b)/hcf)
        print([lcm,hcf])



obj = Solutions()
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
obj.hcf(a, b)