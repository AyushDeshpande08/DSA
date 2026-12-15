
class Queue:

    def __init__(self):
        self.queue = []

    def enqueue(self, value):
        self.queue.append(value)
        print("Inserted:", value)

    def dequeue(self):

        if len(self.queue) == 0:
            print("Queue is Empty")

        else:
            removed = self.queue.pop(0)
            print("Removed:", removed)

    def display(self):
        print("Queue:", self.queue)


q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.dequeue()

q.display()
