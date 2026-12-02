class Solution:
    def insertAtHead(self,head,x):
        '''
        newNode=Node(x)
        newHead=newNode
        current=head
        tail=newNode
        while current!=None:
            copyNode=Node(current.data)
            tail.next=copyNode
            tail=copyNode
            current=current.next
        return newHead
        '''
        newNode=Node(x)
        newNode.next=head
        return newNode