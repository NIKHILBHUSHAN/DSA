class Solution:
    def detectCycle(self,head):
        '''
        visited=set()
        current=head
        while current!=None:
            if current in visited:
                return current
            visited.add(current)
            current=current.next
        return None
        '''
        slow=head
        fast=head
        while fast!=None and fast.next!=None:
            slow=slow.next
            fast=fast.next.next
            if slow==fast:
                break
        if fast==None or fast.next==None:
            return None
        slow=head
        while slow!=fast:
            slow=slow.next
            fast=fast.next
        return slow