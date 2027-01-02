class Solution(object):
    def isValid(self, s):
        st=[]
        d={ "(":")" , "{":"}" , "[":"]" }
        for p in s:
            if p in d.keys():#it only check if p is a key in d 
                st.append(p)
            elif not st:
                return False
            elif d[st[-1]]==p :#we can only check the values of given keys not keys of given values
                st.pop()
            else:
                return False

        if not st:#diff between st==None and (not st)
            return True 
        else:
            return False   
