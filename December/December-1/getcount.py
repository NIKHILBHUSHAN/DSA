class Solution:
    def getCount(self,head):
        '''
        arr=[]
        current=head
        while current!=None:
            arr.append(current.data)
            current=current.next
        return len(arr)
        '''
        count=0
        current=head
        while current!=None:
            count+=1
            current=current.next
        return count