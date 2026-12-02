class Solution:
    def reverseList(self,head):
        '''
        arr=[]
        current=head
        while current!=None:
            arr.append(current.val)
            current=current.next
        current=head
        i=len(arr)-1
        while current!=None:
            current.val=arr[i]
            i-=1
            current=current.next
        return head
        '''
        prev=None
        current=head
        while current!=None:
            nextNode=current.next
            current.next=prev
            prev=current
            current=nextNode
        return prev