from solution.base import Base

class Solution(Base):
    year = 2026
    day = "02"
    pattern = ['r', 'o', 'y', 'g', 'b', 'v']

    def _parse_input(self, data):
        self.matrix = {}
        for i, f in enumerate(self.pattern):
            self.matrix[f] = {}
            for j, t in enumerate(self.pattern):
                s = j - i
                if s < 1:
                    s += 6
                self.matrix[f][t] = s
        return list(data.splitlines()[0])

    def _part1(self):
        p = 'r'
        steps = 0
        for n in self.input:
            steps += self.matrix[p][n]
            p = n
        return steps

    def _part2(self):
        wps = {}
        for w in self.pattern:
            c = self.input.count(w)
            if c > 0:
                wps[w] = c
        p = 'r'
        steps = 0
        while len(wps) > 0:
            d = sorted(
                self.matrix[p].items(),
                key=lambda item: item[1],
                reverse=True
            )
            for e in d:
                if e[0] in wps:
                    steps += e[1] - 6 + wps[e[0]] * 6
                    del wps[e[0]]
                    p = e[0]
                    break
        return steps

        # v1 below was fast, but too simple
        # return len(self.input) * 6 - 5
