class Solution:
    def removeNthFromEnd(self,head,n):
        '''
        arr=[]
        current=head
        while current!=None:
            arr.append(current)
            current=current.next
        index=len(arr)-n
        if index<0:
            return head
        if index==0:
            return head.next
        arr[index-1].next=arr[index].next
        return head
        '''
        dummy=ListNode(0)
        dummy.next=head
        first=dummy 
        second=dummy
        for i in range(n+1):
            if first==None:
                return head
            first=first.next
        while first!=None:
            first=first.next
            second=second.next
        second.next=second.next.next
        return dummy.next