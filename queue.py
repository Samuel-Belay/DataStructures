class LinearQueue:
    def __init__(self, capacity):
        self.queue = []
        self.front = 0
        self.rear = -1
        self.size = 0
        self.capacity = capacity
    
    def enqueue(self, item):
        if not self.is_full():
            self.rear = (self.rear + 1) % self.capacity
            self.queue[self.rear] = item
            self.size += 1
        else:
            print("Queue is full")
    
    def dequeue(self):
        if not self.is_empty():
            item = self.queue[self.front]
            self.front = (self.front + 1) % self.capacity
            self.size -= 1
            return item
        else:
            print("Queue is empty")
            return None
    
    def is_empty(self):
        return len(self.queue) == 0
    
    def is_full(self):
        return self.size == self.capacity

    def call(self):
        if not self.is_empty():
            for item in self.queue:
                print(item)
        else:
            print("There are currently no items in the queue to call.")

def main():
    linearQueue = LinearQueue(10)
    option = input("Choose whether to 'enqueue', 'dequeue' an item onto the queue or 'call' all items (type 'exit' to quit): ")
    while option.lower() != 'exit':
        if option.lower() == "enqueue":
            item = input("Enter an item to enqueue onto the queue: ")
            linearQueue.enqueue(item)
        elif option.lower() == "pop":
            if not linearQueue.is_empty():
                dequeued_item = linearQueue.dequeue()
                print(f"Dequeued item: {dequeued_item}")
            else:
                print("There are currently no items in the queue to extract.")
        elif option.lower() == "call":
            linearQueue.call()
        else:
            print("Invalid option. Please type 'enqueue', 'dequeue', 'call' or 'exit'.")
        option = input("Choose whether to 'enqueue', 'dequeue' an item onto the queue or 'call' all items (type 'exit' to quit): ")

while __name__ == '__main__':
    main()
