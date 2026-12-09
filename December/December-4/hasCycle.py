class Solution:
    def hasCycle(self,head):
        '''
        visited=set()
        current=head
        while current!=None:
            if current in visited:
                return True
            visited.add(current)
            current=current.next
        return False
        '''
        slow=head
        fast=head
        while fast!=None and fast.next!=None:
            slow=slow.next
            fast=fast.next.next
            if slow==fast:
                return True
        return False