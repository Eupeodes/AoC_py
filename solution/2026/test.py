import hashlib

from solution.base import Base

class Solution(Base):
    year = 2026
    day = 'test'
    base = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

    def _parse_input(self, data):
        return data.split('\n')

    def _part1(self):
        data = self.input[0:32]
        return self._do(data)

    def _part2(self):
        return self._do(self.input)

    def _ref(self, data):
        letters = []
        removed = []
        pos = 0
        for move in map(int, data):
            pos += move
            i = pos
            for j in removed:
                if j > i:
                    break
                i += 1
            letters.append(chr(ord('A') + i % 26))
            removed.insert(i - pos, i)
        return ''.join(letters)

    def _do(self, data):
        pos = 0
        res = []
        taken = []
        for a in map(int, data):
            pos += + a
            i = pos
            for p in taken:
                if p <= i:
                    i += 1
            res.append(self.base[i % 26])
            taken.insert(i - pos, i)
        return hashlib.sha256(''.join(res).encode("utf-8")).hexdigest()
