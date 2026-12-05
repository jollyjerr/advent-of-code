from itertools import product


class FancyMicrowave():
    def __init__(self):
        self.screen_space = 4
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
        # open question, is '000' blank? I think yes
        # return len(self.screen) == 1 and self.screen[0] == 0
        return self.value() == 0

    def value(self):
        return int(''.join(str(v) for v in self.screen))

    def set_by_value(self, value):
        new_screen = [str(v) for v in str(value)]
        if len(new_screen) > self.screen_space:
            return
        self.screen = [str(v) for v in str(value)]

    def append(self, a):
        if self.is_blank():
            self.screen = [str(a)]
        else:
            if len(self.screen) == self.screen_space:
                return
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

    # brute force because n = 3 and m = instructions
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


def execute(instructions):
    microwave = FancyMicrowave()
    for instruction in instructions:
        microwave.execute(instruction)
    return microwave.value()


# figured out this is a search problem in disguise by examining when duplicates happen
# this solution has to be right but recursive search is too deep :/
# def search(options, current, seen, depth):
#     # if depth > 9:
#     #     return
#     for instruction in options:
#         check = current + [instruction]
#         value = execute(check)
#         if value not in seen:
#             print(instruction)
#             seen.add(value)
#             search(options, check, seen, depth + 1)


def part_two(path):
    instructions = read_input(path)
    microwave = FancyMicrowave()

    # switching recursive non-memo search to iterative DFS, looked up DFS for reference
    # ugh I miss pre-ai days when my brain worked :(
    seen = {0}
    stack = [0]
    while stack:
        value = stack.pop()
        for instruction in instructions:
            microwave.set_by_value(value)
            microwave.execute(instruction)
            result = microwave.value()
            if result not in seen:
                seen.add(result)
                stack.append(result)

    return sum(seen)


assert part_one('../data/5.1.txt') == 4268
print('pt one', part_one('../data/5.2.txt'))

assert part_two('../data/5.1.txt') == 35332647
print('pt two', part_two('../data/5.2.txt'))

# for instruction in instructions:
#     # start at each point and walk as far as possible, any more is all duplicates?
#     all = [instruction]
#     for i in range(1, 10):
#         for j in instructions:
#             all.append(j)
#             print(all)
#             all.pop()


# all = []
# for i in range(3):
#     all = all + list(product(instructions, repeat=i))
#
# microwave = FancyMicrowave()
# out = set()
#
# for inst_set in all:
#     microwave.clear()
#     for instruction in inst_set:
#         microwave.execute(instruction)
#     if microwave.value() in out:
#         print('duplicate', inst_set)
#     else:
#         print('unique', inst_set)
#     out.add(microwave.value())
#     print(out)
#
# print(sum(out))
