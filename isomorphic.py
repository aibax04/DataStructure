class Solutions ():
    def isomorphic(self,s,t):

        if len(s) == len(t):
            uniue_s = set(s)
            uniue_t = set(t)
            if len(uniue_s) == len(uniue_t):
                mapping = {}
                for i in range(len(s)):
                    if s[i] not in mapping:
                        mapping[s[i]] = t[i]
                    elif mapping[s[i]] != t[i]:
                        print ("False")
                print ("True")
        

obj = Solutions()
s = input()
t = input()
obj.isomorphic(s,t)