class Solutions ():
    def palindrome(self,s :str):
        clean_char = []

        for char in s :
            if 'a' <= char <= 'z' or 'A' <= char <= 'Z' or '0' <= char <= '9' :
                clean_char.append(char.lower())


        cleaned_s = "".join(clean_char)

        if cleaned_s == cleaned_s[::-1] :
            print ("True")
        else :
            print ("False")


obj =  Solutions()
arr = str(input())
obj.palindrome(arr)