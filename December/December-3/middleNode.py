class Solution:
    def middleNode(self,head):
        '''
        arr=[]
        current=head
        while current!=None:
            arr.append(current)
            current=current.next
        return arr[len(arr)//2]
        '''
        slow=head
        fast=head
        while fast!=None and fast.next!=None:
            slow=slow.next
            fast=fast.next.next
        return slow