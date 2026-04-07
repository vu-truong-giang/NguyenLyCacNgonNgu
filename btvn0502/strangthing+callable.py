from typing import Iterable, List

class SortStrategy:
    def __call__(self, data: Iterable) -> List:
        raise NotImplementedError
    
class MergeSortStrategy(SortStrategy):
    def __call__(self, data):
        data = list(data)
        if len(data) <= 1:
            return data

        mid = len(data) // 2
        left = self(data[:mid])
        right = self(data[mid:])

        return self.merge(left, right)

    def merge(self, left, right):
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        return result + left[i:] + right[j:]
    
class QuickSortStrategy(SortStrategy):
    def __call__(self, data):
        data = list(data)
        if len(data) <= 1:
            return data

        pivot = data[0]
        left = [x for x in data[1:] if x <= pivot]
        right = [x for x in data[1:] if x > pivot]

        return self(left) + [pivot] + self(right)


class SortContext:
    def __init__(self, strategy: SortStrategy):
        self.strategy = strategy

    def sort(self, data):
        return self.strategy(data)


data = [5, 2, 9, 1, 3]

ctx = SortContext(MergeSortStrategy())
print(ctx.sort(data))

ctx = SortContext(QuickSortStrategy())
print(ctx.sort(data))