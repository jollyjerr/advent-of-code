from itertools import product


class FancyMicrowave():
    def __init__(self):
        self.screen = ['0']

    def execute(self, instruction):
        if instruction[0] == 'o':
            self.octal()
        elif instruction[0] == 'b':
            self.backspace()
        elif instruction[0] == 'append':
            self.append(instruction[1])
        elif instruction[0] == 'multiply':
            self.multiply(instruction[1])
        elif instruction[0] == 'divide':
            self.divide(instruction[1])
        elif instruction[0] == 'replace':
            self.replace(instruction[1], instruction[2])
        else:
            raise RuntimeError(instruction)

    def clear(self):
        self.screen = ['0']

    def is_blank(self):
        # open question, is '000' blank?
        # return len(self.screen) == 1 and self.screen[0] == 0
        return self.value() == 0

    def value(self):
        return int(''.join(str(v) for v in self.screen))

    def set_by_value(self, value):
        self.screen = [str(v) for v in str(value)]

    def append(self, a):
        if self.is_blank():
            self.screen = [str(a)]
        else:
            self.screen.append(str(a))

    def multiply(self, a):
        self.set_by_value(self.value() * a)

    def divide(self, a):
        self.set_by_value(self.value() // a)

    def replace(self, a, b):
        for idx, i in enumerate(self.screen):
            if i == str(a):
                self.screen[idx] = str(b)

    def octal(self):
        self.set_by_value(f"{self.value():o}")

    def backspace(self):
        if len(self.screen) <= 1:
            self.clear()
        else:
            self.screen.pop()


def read_input(path):
    with open(path, "r") as file:
        out = []
        for line in file:
            for cdx, char in enumerate(line):
                if char == '[':
                    instruction = line[cdx + 1]
                    if instruction == '*':
                        out.append(('multiply', int(line[cdx + 2])))
                    elif instruction == '/':
                        out.append(('divide', int(line[cdx + 2])))
                    elif instruction == 'o':
                        out.append(('octal'))
                    elif instruction == 'b':
                        out.append(('backspace'))
                    elif instruction.isdigit():
                        follow = line[cdx + 2]
                        if follow == ']':
                            out.append(('append', int(instruction)))
                        else:
                            out.append(('replace', int(instruction), int(line[cdx + 4])))
                else:
                    continue
        return out


def part_one(path):
    instructions = read_input(path)

    all = []
    for i in range(4):
        all = all + list(product(instructions, repeat=i))

    microwave = FancyMicrowave()
    out = set()
    for instruction in all:
        microwave.clear()
        for i in instruction:
            microwave.execute(i)
        out.add(microwave.value())

    return sum(out)


print(part_one('../data/5.1.txt'))
print(part_one('../data/5.2.txt'))
