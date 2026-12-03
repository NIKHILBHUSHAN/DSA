class Solution:
    def getNthFromLast(self,head,n):
        '''
        arr=[]
        current=head
        while current!=None:
            arr.append(current)
            current=current.next
        index=len(arr)-n
        if index<0:
            return -1
        return arr[index].data
        '''
        first=head
        second=head
        for i in range(n):
            if first==None:
                return -1
            first=first.next
        while first!=None:
            first=first.next
            second=second.next
        return second.data if second!=None else -1