class NumFinder:
    def __init__(self):
        self.smallest = float("inf")
        self.largest = float("-inf")

    def find(self, nums):
        """Return (smallest, largest) of nums."""
        self.smallest = float("inf")
        self.largest = float("-inf")
        for n in nums:
            if n < self.smallest:
                self.smallest = n
            if n > self.largest:
                self.largest = n
        return self.smallest, self.largest
