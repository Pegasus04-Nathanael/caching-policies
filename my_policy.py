###################
### My Policy   ###
###################

class MyPolicy:
    """
    Implementation of the Adaptive Replacement Cache (ARC) policy.
    
    ARC dynamically balances between recency and frequency by maintaining 
    four lists:
    - T1: Recent pages (in cache)
    - T2: Frequent pages (in cache)
    - B1: Recent pages (evicted/ghost)
    - B2: Frequent pages (evicted/ghost)
    
    The algorithm tunes a parameter 'p' which determines the target size of T1.
    """

    def __init__(self, _state, _capacity):
        """
        Initialize the ARC policy.
        
        Args:
            _state (list): Initial list of files in the cache.
            _capacity (int): Maximum number of files the cache can hold.
        """
        self.c = _capacity  # Cache capacity
        self.p = 0          # Target size for the recency list T1
        
        # T1: Pages that have been accessed only once recently (in cache)
        # T2: Pages that have been accessed at least twice recently (in cache)
        # B1: Ghost list for T1 (removed from cache but were recently in T1)
        # B2: Ghost list for T2 (removed from cache but were recently in T2)
        
        # Initial state setup:
        # We assume the initial state is entirely "recent" for simplicity, 
        # or we could split it. Let's start with T1 containing initial state.
        self.t1 = list(_state)  
        self.t2 = []
        self.b1 = []
        self.b2 = []
        
        # Ensure self.state reflects the actual cache content (T1 U T2)
        # The simulation script accesses .state directly to check for hits.
        self.state = self.t1 + self.t2

    def replace(self, args):
        """
        Subroutine to decide which page to evict (from T1 or T2) to make room.
        
        Args:
            args: The file being accessed (arg in original paper logic, though not strict dependency here)
        """
        # If T1 has more than p pages, we can evict from T1 to B1.
        # OR if T1 is full (reaches p) AND the new page is in B2 (we are increasing frequency bias),
        # we might still evict from T1?
        # Standard ARC logic:
        # if (|T1| >= 1) and ((x in B2 and |T1| == p) or (|T1| > p)):
        #     move LRU of T1 to MRU of B1
        # else:
        #     move LRU of T2 to MRU of B2
        
        len_t1 = len(self.t1)
        
        # If accessing a page in B2, we are expanding T2 preference.
        # So we evict from T1 if it's meeting its target p.
        condition_1 = (len_t1 >= 1) and (args in self.b2) and (len_t1 == self.p)
        
        # If T1 is larger than target p, we need to shrink it.
        condition_2 = (len_t1 > self.p)
        
        if condition_1 or condition_2:
            # Evict LRU from T1 to B1
            if self.t1:
                evicted = self.t1.pop(0) # 0 is LRU in python list if we append to end
                self.b1.append(evicted)
        else:
            # Evict LRU from T2 to B2
            if self.t2:
                evicted = self.t2.pop(0) # 0 is LRU
                self.b2.append(evicted)

    def policy(self, file):
        """
        Execute the ARC policy for a requested file.
        
        Args:
            file: The file being requested.
        """
        
        # Case 1: x is in T1 or T2 (Cache Hit)
        if file in self.t1:
            # Move x to MRU of T2
            self.t1.remove(file)
            self.t2.append(file)
        
        elif file in self.t2:
            # Move x to MRU of T2
            self.t2.remove(file)
            self.t2.append(file)
            
        # Case 2: x is in B1 (Cache Miss, but was recently in T1)
        # This implies we should have had a larger T1. Increase p.
        elif file in self.b1:
            # Adaptation: increase p
            # delta = 1 if |B1| >= |B2| else |B2| / |B1|
            len_b1 = len(self.b1)
            len_b2 = len(self.b2)
            
            delta = 1
            if len_b1 >= len_b2:
                delta = 1
            else:
                # Avoid division by zero naturally as len_b1 >= 1 here (since file in b1)
                delta = len_b2 / len_b1
            
            self.p = min(self.c, self.p + delta)
            
            # Perform replacement to free space
            self.replace(file)
            
            # Move x from B1 to MRU of T2
            self.b1.remove(file)
            self.t2.append(file)
            
        # Case 3: x is in B2 (Cache Miss, but was recently in T2)
        # This implies we should have had a larger T2. Decrease p.
        elif file in self.b2:
            # Adaptation: decrease p
            # delta = 1 if |B2| >= |B1| else |B1| / |B2|
            len_b1 = len(self.b1)
            len_b2 = len(self.b2)
            
            delta = 1
            if len_b2 >= len_b1:
                delta = 1
            else:
                delta = len_b1 / len_b2
                
            self.p = max(0, self.p - delta)
            
            # Perform replacement to free space
            self.replace(file)
            
            # Move x from B2 to MRU of T2
            self.b2.remove(file)
            self.t2.append(file)
            
        # Case 4: x is not in T1, T2, B1, B2 (Total Miss)
        else:
            len_l1 = len(self.t1) + len(self.b1)
            len_l2 = len(self.t2) + len(self.b2)
            
            # Case A: L1 has filled up (L1 = c). 
            if len_l1 == self.c:
                if len(self.t1) < self.c:
                    # Delete LRU of B1
                    if self.b1:
                        self.b1.pop(0)
                    # Replace to free space in cache
                    self.replace(file)
                else:
                    # B1 is empty, T1 is full.
                    # Delete LRU of T1
                    if self.t1:
                        self.t1.pop(0)
            
            # Case B: L1 has accumulated less than c pages, but L1+L2 >= c (so L2 is full or combined is full)
            elif (len_l1 < self.c) and ((len_l1 + len_l2) >= self.c):
                if (len_l1 + len_l2) == 2 * self.c:
                    # Delete LRU of B2
                    if self.b2:
                        self.b2.pop(0)
                # Replace to free space in cache
                self.replace(file)
            
            # Put x in MRU of T1
            self.t1.append(file)

        # Update the public state variable for the simulation to read
        self.state = self.t1 + self.t2
