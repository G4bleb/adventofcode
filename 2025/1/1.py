def solve1() -> None:
    zero_counter = 0

    with open('input.txt', 'r') as f:
        current_position = 50

        while line := f.readline():
            direction = line[0]  # 'R' or 'L'
            clicks = int(line[1:])  # number
            if direction == 'L':
                clicks *= -1

            current_position += clicks
            if current_position > 99 or current_position < 0:
                current_position %= 100
            if current_position == 0:
                zero_counter += 1
    print(zero_counter)


# Terribly inefficient solution
class Dial:
    def __init__(self) -> None:
        self.position = 50

    # Rotate one tick 'L' or 'R'
    # Returns whether current position is 0
    def tick(self, dir: str) -> bool:
        if dir == 'L':
            self.position -= 1
            if self.position == -1:
                self.position = 99
        else:
            self.position += 1
            if self.position == 100:
                self.position = 0
        return self.position == 0


def solve2_inefficiently() -> None:
    zero_counter = 0

    with open('input.txt', 'r') as f:
        dial = Dial()

        while line := f.readline():
            direction = line[0]  # 'R' or 'L'
            clicks = int(line[1:])  # number

            for _ in range(clicks):
                if dial.tick(direction):
                    zero_counter += 1

    print(zero_counter)


solve1()
solve2_inefficiently()
