class Solution:
    def isHappy(self,n):
        '''
        visited=set()
        while n!=1:
            if n in visited:
                return False
            visited.add(n)
            total=0
            while n>0:
                digit=n%10
                total+=digit*digit
                n=n//10
            n=total
        return True
        '''
        def getNext(num):
            total=0
            while num>0:
                digit=num%10
                total+=digit*digit
                num=num//10
            return total
        slow=n
        fast=n
        while fast!=1 and getNext(fast)!=1:
            slow=getNext(slow)
            fast=getNext(getNext(fast))
            if slow==fast:
                return False
        return True