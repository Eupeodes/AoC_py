from solution.base import Base


class Solution(Base):
    year = 2026
    day = "03"

    def _parse_input(self, data):
        d = []
        for line in data.splitlines():
            d.append(list(line))
        return d

    def _get_point(self, x, y):
        if 0 <= y < len(self.input) and 0 <= x < len(self.input[y]):
            return self.input[y][x]
        return '-'

    def _part1(self):
        h = len(self.input)
        w = len(self.input[0])
        res = 0
        for x, l in enumerate(self.input):
            for y, t in enumerate(l):
                if t == '#':
                    d = min(h - y, w - x)
                    for i in range(1, d):
                        dx = x + i
                        dy = y + i
                        r = (
                            self._get_point(x, dy) +
                            self._get_point(dx, dy) +
                            self._get_point(dx, y)
                        )
                        if r == '###':
                            res += 1
        return res

    def _part2(self):
        h = len(self.input)
        w = len(self.input[0])
        m = max(w,h)
        res = 0
        for y, l in enumerate(self.input):
            for x, t in enumerate(l):
                if t == '#':
                    d = min(h - y, w - x)
                    for i in range(1, d):
                        dx = x + i
                        dy = y + i
                        r = (
                            self._get_point(x, dy) +
                            self._get_point(dx, dy) +
                            self._get_point(dx, y)
                        )
                        if r == '###':
                            res += 1
                        for o in range(1, m):
                            r = (
                                self._get_point(x - o, dy) +
                                self._get_point(dx - o, dy + o) +
                                self._get_point(dx, y + o)
                            )
                            if r == '###':
                                res += 1
        return res
