class Solution:
    def reverseBetween(self,head,left,right):
        '''
        arr=[]
        current=head
        while current!=None:
            arr.append(current.val)
            current=current.next
        i=left-1
        j=right-1
        while i<j:
            arr[i],arr[j]=arr[j],arr[i]
            i+=1
            j-=1
        current=head
        i=0
        while current!=None:
            current.val=arr[i]
            i+=1
            current=current.next
        return head
        '''
        dummy=ListNode(0)
        dummy.next=head
        prev=dummy
        for i in range(left-1):
            prev=prev.next
        current=prev.next
        for i in range(right-left):
            nextNode=current.next
            current.next=nextNode.next
            nextNode.next=prev.next
            prev.next=nextNode
        return dummy.next