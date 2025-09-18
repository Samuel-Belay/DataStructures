class LinearQueue:
    def __init__(self, capacity):
        self.queue = []
        self.capacity = capacity

    def enqueue(self, item):
        if len(self.queue) < self.capacity:
            self.queue.append(item)
        else:
            print("Queue is full.")

    def dequeue(self):
        if not self.is_empty():
            return self.queue.pop(0)
        else:
            print("Queue is empty.")
            return None

    def is_empty(self):
        return len(self.queue) == 0

    def call(self):
        if not self.is_empty():
            for item in self.queue:
                print(item)
        else:
            print("There are currently no items in the queue to call.")

class CircularQueue:
    def __init__(self, capacity):
        self.queue = [None] * capacity
        self.capacity = capacity
        self.front = 0
        self.rear = -1
        self.size = 0

    def enqueue(self, item):
        if self.is_full():
            print("Queue is full.")
            return
        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = item
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            print("Queue is empty.")
            return None
        item = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return item

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def call(self):
        if self.is_empty():
            print("There are currently no items in the queue to call.")
            return
        index = self.front
        for i in range(self.size):
            print(self.queue[index])
            index = (index + 1) % self.capacity

def main():
    choice = input("Would you like to use a linear or circular queue? ('c' or 'l'): ").strip().lower()
    while choice != "c" and choice != "l":
        choice = input("Enter 'c' or 'l': ")
    capacity = int(input("Enter a size for this queue (1 to 10): "))
    while capacity < 1 or capacity > 10:
        capacity = int(input("Enter a size between 1 to 10 inclusive: "))

    queue = CircularQueue(capacity) if choice == 'c' else LinearQueue(capacity)

    while True:
        option = input("\nChoose to 'enqueue', 'dequeue', or 'call' items (type 'exit' to quit): ").strip().lower()
        if option == 'exit':
            break
        elif option == 'enqueue':
            item = input("Enter an item to enqueue: ")
            queue.enqueue(item)
        elif option == 'dequeue':
            item = queue.dequeue()
            if item is not None:
                print(f"Dequeued item: {item}")
        elif option == 'call':
            queue.call()
        else:
            print("Please enter 'enqueue', 'dequeue', or 'call'")

if __name__ == '__main__':
    main()
