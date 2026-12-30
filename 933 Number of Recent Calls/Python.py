# 933 Number of Recent Calls
# Language: Python
# Runtime: Not recorded
# Memory: Not recorded

import collections


class RecentCounter:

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
