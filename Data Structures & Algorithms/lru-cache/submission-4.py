class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.ms = capacity
        self.cs = 0
        self.d = dict()
        self.head = None
        self.tail = None
    def get(self, key: int) -> int:
        # print(key,self.tail,self.d[key])
        if self.cs ==0 or self.d.get(key,-1) == -1: return -1
        if self.d[key] != self.head:
            if self.d[key] != self.tail:
                self.d[key].next.prev = self.d[key].prev
            else:
                self.tail = self.tail.prev
            self.d[key].prev.next = self.d[key].next
            self.d[key].next = self.head
            self.head.prev = self.d[key]
            self.head = self.d[key]
            self.head.prev = None
        return self.d[key].val
    def put(self, key: int, value: int) -> None:
        if self.d.get(key,-1) != -1:
            self.d[key].val = value
            if self.d[key] != self.head:
                if self.d[key] != self.tail:
                    self.d[key].next.prev = self.d[key].prev
                else:
                    self.tail = self.tail.prev
                self.d[key].prev.next = self.d[key].next
                self.d[key].next = self.head
                self.head.prev = self.d[key]
                self.head = self.d[key]
                self.head.prev = None
        else:
            self.d[key] = Node(key, value)
            if self.cs == 0:
                self.cs = 1
                self.head = self.tail = self.d[key]
            else:
                if self.cs >= self.ms:
                    self.d[self.tail.key] = -1
                    if self.tail.prev:
                        self.tail = self.tail.prev
                        self.tail.next = None
                        self.head.prev = self.d[key]
                        self.d[key].next = self.head
                        self.head = self.d[key]
                    else:
                        self.head = self.tail = self.d[key]

                else:
                    self.cs+=1
                    self.head.prev = self.d[key]
                    self.d[key].next = self.head
                    self.head = self.d[key]
        # print(key,value,self.cs,self.d)
        
