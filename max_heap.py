class MaxHeap:
    """Custom max heap; higher frequency has higher priority."""
    def __init__(self):
        self.items = []

    def __len__(self):
        return len(self.items)

    def push(self, word: str, frequency: int):
        self.items.append((int(frequency), word))
        self._sift_up(len(self.items) - 1)

    def pop(self):
        if not self.items:
            raise IndexError("pop from empty heap")
        self._swap(0, len(self.items) - 1)
        frequency, word = self.items.pop()
        if self.items:
            self._sift_down(0)
        return word, frequency

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.items[index] <= self.items[parent]:
                break
            self._swap(index, parent)
            index = parent

    def _sift_down(self, index):
        size = len(self.items)
        while True:
            left = 2 * index + 1
            right = left + 1
            largest = index
            if left < size and self.items[left] > self.items[largest]:
                largest = left
            if right < size and self.items[right] > self.items[largest]:
                largest = right
            if largest == index:
                break
            self._swap(index, largest)
            index = largest

    def _swap(self, a, b):
        self.items[a], self.items[b] = self.items[b], self.items[a]
