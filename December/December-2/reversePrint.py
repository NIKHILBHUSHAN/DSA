class Solution:
    def reversePrint(self,head):
        '''
        arr=[]
        current=head
        while current!=None:
            arr.append(current.val)
            current=current.next
        res=[]
        i=len(arr)-1
        while i>=0:
            res.append(arr[i])
            i-=1
        return res
        '''
        res=[]
        def solve(current):
            if current==None:
                return
            solve(current.next)
            res.append(current.val)
        solve(head)
        return res