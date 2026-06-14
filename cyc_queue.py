class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class PythonQueue:
    def __init__(self):
        self.first = None
        self.last = None
        self.count = 0
    
    def pust(self):
        return self.first is None
    
    def clear(self):
        if self.pust():
            return
        
        if self.last is not None:
            self.last.next = None
        
        while self.first is not None:
            temp = self.first
            self.first = self.first.next
            del temp
        
        self.first = None
        self.last = None
        self.count = 0
    
    def new_element(self, value):
        new_node = Node(value)
        
        if self.pust():
            self.first = new_node
            self.last = new_node
            new_node.next = new_node
        else:
            new_node.next = self.first
            self.last.next = new_node
            self.last = new_node
        
        self.count += 1
    
    def remove_element(self):
        if self.pust():
            return None
        
        value = self.first.data
        
        if self.first is self.last:
            del self.first
            self.first = None
            self.last = None
        else:
            temp = self.first
            self.first = self.first.next
            self.last.next = self.first
            del temp
        
        self.count -= 1
        return value
    
    def get_count(self):
        return self.count
    
    def get_all_elements(self):
        if self.pust():
            return []
        
        arr = []
        cur = self.first
        for i in range(self.count):
            arr.append(cur.data)
            cur = cur.next
        return arr
    
    def reverse_queue(self):
        if self.count <= 1:
            return
        
        n = self.count
        arr = []
        
        for i in range(n):
            val = self.remove_element()
            arr.append(val)
        
        for i in range(n - 1, -1, -1):
            self.new_element(arr[i])
    
    # Алиасы для совместимости с GUI
    def push(self, value):
        self.new_element(value)
    
    def pop(self):
        return self.remove_element()
    
    def size(self):
        return self.get_count()
    
    def get_all(self):
        return self.get_all_elements()
    
    def reverse(self):
        self.reverse_queue()
    
    def is_empty(self):
        return self.pust()