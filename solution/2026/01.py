from solution.base import Base

class Solution(Base):
    year = 2026
    day = "01"

    def _parse_input(self, data):
        res = {}
        for item in data.splitlines():
            if item in res:
                res[item] += 1
            else:
                res[item] = 1
        return sorted(res.items(), key=lambda item: item[1])

    def _multiply(self, res):
        pr = 1
        for em in res:
            print(em[0])
            pr *= int(em[0])

        return pr

    def _part1(self):
        return self._multiply(self.input[-3:])

    def _part2(self):
        return self._multiply(self.input[:3])
