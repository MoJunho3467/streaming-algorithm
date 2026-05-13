import hashlib


class BloomFilter:
    def __init__(self, bit_size, hash_count):
        self.bit_size = bit_size
        self.hash_count = hash_count
        self.bit_array = bytearray(bit_size)

    def _hashes(self, item):
        item = str(item)

        for i in range(self.hash_count):
            data = f"{item}_{i}".encode("utf-8")
            hash_value = int(hashlib.md5(data).hexdigest(), 16)
            yield hash_value % self.bit_size

    def add(self, item):
        for index in self._hashes(item):
            self.bit_array[index] = 1

    def contains(self, item):
        for index in self._hashes(item):
            if self.bit_array[index] == 0:
                return False
        return True

    def memory_usage(self):
        return len(self.bit_array)