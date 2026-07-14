from linked_list import LinkedList
from linked_list_node import LinkedListNode

def remove_nth_last_node(head, n):
  first = head
  last = head
  
  cnt = 1
  while cnt <= n:
    last = last.next
    cnt += 1
  
  if last == None:
    head = head.next
    return head
  
  prev = None
  while last.next != None:
    first = first.next
    last = last.next
    
  first.next = first.next.next
  return head

