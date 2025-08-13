class Stack:
    def __init__(self):
        self.stack = []
        self.max_size = 100

    def push(self, item):
        if len(self.stack) < self.max_size:
            self.stack.append(item)
        else:
            print("Error: Stack overflow")
    
    def pop(self):
        if len(self.stack) < self.max_size:
            return self.stack.pop()
        else:
            print("Error: Stack underflow")
            return None
    
    def is_empty(self):
        return len(self.stack) == 0
    
    def is_full(self):
        return len(self.stack) == self.max_size
    
    def call(self):
        if not self.is_empty():
            for item in self.stack:
                print(item)
        else:
            print("There are currently no items in the stack to call.")

def main():
    stack = Stack()
    option = input("Choose whether to 'push', 'pop' an item onto the stack or 'call' all items (type 'exit' to quit): ")
    while option.lower() != 'exit':
        if option.lower() == "push":
            item = input("Enter an item to push onto the stack: ")
            stack.push(item)
        elif option.lower() == "pop":
            if not stack.is_empty():
                popped_item = stack.pop()
                print(f"Popped item: {popped_item}")
            else:
                print("There are currently no items in the stack to pop.")
        elif option.lower() == "call":
            stack.call()
        else:
            print("Invalid option. Please type 'push', 'pop', 'call' or 'exit'.")
        option = input("Choose whether to 'push' or 'pop' an item onto the stack or 'call' all items (type 'exit' to quit): ")

while __name__ == '__main__':
    main()
