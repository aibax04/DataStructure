class solutions ():
    def reverse (self , string):

        words = string.split()[::-1]
        reverse_wods = " ".join(words)
        print(reverse_wods)

obj = solutions()
string = input ("enter a string")
obj.reverse(string)