class Solution(object):
    def removeDuplicates(self, s):
        stack=[]#list is used as stack data type
        for ch in s:#for every charadcter in string s 
            if stack and stack[-1]==ch:# if stack is not empty and top of stack==incoming character 
                stack.pop()#when the incoming character and top of stack are same we remove the top
            else:
                stack.append(ch)#else we insert the new element in stack 
        return "".join(stack)# join oeration returns a continuous string 
        #UNLIKE A LIST THAT RETURNS ["C","A"]
        