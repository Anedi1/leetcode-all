class RecentCounter(object):
   
    def __init__(self):
        self.queue = collections.deque()

    def ping(self, t):
        """
        :type t: int
        :rtype: int
        """
        self.queue.append(t)

        while self.queue and self.queue[0] < t - 3000:
            self.queue.popleft()

        return len(self.queue)
    
    # Sliding window problem
    # Time complexity: O(n) for each ping, where n is the number of pings in the queue.
    # Space complexity: O(n) for the queue to store the pings.