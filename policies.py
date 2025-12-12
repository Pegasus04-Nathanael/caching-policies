########################
### Caching Policies ###
########################

import random

class FIFO:
    def __init__(self, _state, _capacity):
        self.state = _state
        self.capacity = _capacity

    def insert(self, file, position):
        if position == -1:
            self.state.append(file)
        else:
            self.state.insert(position, file)
    
    def evict(self, position):
        self.state.pop(position)
    
    def move(self, file, position):
        self.state.remove(file)                  # move file to the front
        self.state.insert(position, file)        

    # First-In, First-Out (FIFO)
    def policy(self, file):
        if file in self.state:                         # if cache hit
            pass                                        # do nothing
        else:                                           # if cache miss
            if len(self.state) == self.capacity:      # if cache is full
                self.evict(0)                         # evict the file at the rear
            self.insert(file, -1)                       # insert file at the front

class LFU:
    def __init__(self, _state, _capacity, _catalog_size):
        self.state = _state
        self.capacity = _capacity
        self.catalog_size = _catalog_size

        self.counter = {i: 1 for i in self.state}

    def insert(self, file, position):
        if position == -1:
            self.state.append(file)
        else:
            self.state.insert(position, file)
    
    def evict(self, position):
        self.state.pop(position)
    
    def move(self, file, position):
        self.state.remove(file)                  # move file to the front
        self.state.insert(position, file)        

    def policy(self, file):
        if file in self.state:                          # if cache hit
            self.counter[file] += 1
        else:                                           
            if len(self.state) == self.capacity:     
                f_out = min(self.counter, key=self.counter.get)
                del self.counter[f_out]
                self.evict(self.state.index(f_out))                         
            self.insert(file, -1)   
            self.counter[file] = 1                    

class LRU:
    def __init__(self, _state, _capacity):
        self.state = _state
        self.capacity = _capacity

    def insert(self, file, position):
        if position == -1:
            self.state.append(file)
        else:
            self.state.insert(position, file)
    
    def evict(self, position):
        self.state.pop(position)
    
    def move(self, file, position):
        self.state.remove(file)                  # move file to the front
        self.state.insert(position, file)        

    def policy(self, file):
        if file in self.state:                               # if cache hit
            self.move(file, -1)                         # move file to the front
        else:                                           # if cache miss
            if len(self.state) == self.capacity:      # if cache is full
                self.evict(0)                         # evict the file at the front
            self.insert(file, -1)                       # insert file at the rear

class QLRU:
    def __init__(self, _state, _capacity, _q):
        self.state = _state
        self.capacity = _capacity
        self.q = _q

    def insert(self, file, position):
        if position == -1:
            self.state.append(file)
        else:
            self.state.insert(position, file)
    
    def evict(self, position):
        self.state.pop(position)
    
    def move(self, file, position):
        self.state.remove(file)                  
        self.state.insert(position, file)        

    def policy(self, file):
        if file in self.state:                               
            self.move(file, -1)                        
        else:  
            if random.uniform(0,1) < self.q:                                         
                if len(self.state) == self.capacity:      
                    self.evict(0)                         
                self.insert(file, -1)                       