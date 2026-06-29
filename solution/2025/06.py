import re
from solution.base import Base

class Solution(Base):
    year = 2025
    day = "06"

    def _parse_input(self, data):
        lines = data.splitlines()
        operators = lines.pop()
        regex = '([+\\-\\*\\/][ ]*)(?: |$)'
        matches = re.findall(regex, operators)
        widths = []
        operators = []
        for match in matches:
            widths.append(len(match))
            operators.append(match.strip())
        numbers = []
        i = 0
        for l in lines:
            numbers.append([])
            c = 0
            for w in widths:
                numbers[i].append(l[c:c+w])
                c += w + 1
            i += 1
        return {'operators': operators, 'numbers': numbers}

    def _part1(self):
        output = 0
        for i, o in enumerate(self.input['operators']):
            for l, line in enumerate(self.input['numbers']):
                v = int(line[i])
                if l == 0:
                    s = v
                else:
                    s = eval(f's {o} v')
            output += s
        return output

    def _part2(self):
        output = 0
        for i, o in enumerate(self.input['operators']):
            n = []
            for line in self.input['numbers']:
                n.append(line[i])
            for c in range(0, len(n[0])):
                d = ''
                for v in n:
                    d += str(v)[c:c+1]
                if c == 0:
                    s = int(d)
                else:
                    s = eval(f's {o} int(d)')
            output += s
        return output
