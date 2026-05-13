import hashlib


class CountMinSketch:
    def __init__(self, width, depth):
        self.width = width
        self.depth = depth
        self.table = [[0] * width for _ in range(depth)]

    def _hash(self, item, seed):
        item = str(item)
        data = f"{item}_{seed}".encode("utf-8")
        hash_value = int(hashlib.md5(data).hexdigest(), 16)
        return hash_value % self.width

    def add(self, item):
        for d in range(self.depth):
            index = self._hash(item, d)
            self.table[d][index] += 1

    def estimate(self, item):
        values = []

        for d in range(self.depth):
            index = self._hash(item, d)
            values.append(self.table[d][index])

        return min(values)

    def memory_usage(self):
        return self.width * self.depth * 8