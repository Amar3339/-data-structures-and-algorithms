class Node:
    def __init__(self,value=None):
        self.data=value     #first partition data
        self.next=None      # second partition next
        self.previous=None  #third partition previous
        
class DoublyLL: #we make class of this beacuse we use all functions in this 
        def __init__(self):
            self.head=None

           #  we make function for insertion at the end ,we take value that refer which we value we want to insert
        def insertAtEnd(self,value): 
            temp=Node(value)
            if self.head==None:
                self.head=temp
                return
            t=self.head # t is assign as assistant of head
            while t.next!=None:
                t=t.next #t moves forward untill its become none
            t.next=temp
            temp.prev=t 
            
            #now we want to make insertion at begins ,so we connect head to first node ,but
            #before connecting head we connect temp which temp point head .abs
        def insertAtBeg(self,value):
            temp=Node(value)
            if self.head==None:  #if head is none than heand becomme the value which i want to store
                self.head=temp
                return
            temp.next=self.head #else cindition temp.next become self.head
            self.head.prev=temp
            self.head=temp
            
        # inserttion at middle
        # we use searching method by which me check the value and right the value we insert
        def insertAtMid(self,value,x):
            t=self.head
            while t.next!=None:
                if t.data==x:
                    break
                else:
                    t=t.next
            temp=Node(value)
            temp.next=t.next
            t.next.prev=temp
            t.next=temp
            temp.prev=t
            
        # for print wwe make a print function
        def printDL(self):
            t1=self.head
            while t1.next!=None:
                print(t1.data)
                t1=t1.next
            print(t1.data)
obj=DoublyLL()
obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtEnd(40)
obj.insertAtBeg(3)
obj.insertAtMid(70,30)

obj.printDL()

            
        
                
            
            
        
    
        
        
        