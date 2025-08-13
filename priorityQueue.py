import heapq

class PriorityQueue:
    def __init__(self):
        self.queue = []
        self.index = 0

    def enqueue(self, item, priority):
        heapq.heappush(self.queue, (priority, self.index, item))
        self.index += 1

    def dequeue(self):
        if self.queue:
            return heapq.heappop(self.queue)[-1]
        else:
            print("Queue is empty")
            return None
        
    def is_empty(self):
        return len(self.queue) == 0
    