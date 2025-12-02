def repeats_twice(to_check: str) -> bool:
    half_length = len(to_check) // 2
    for i in range(half_length):
        if to_check[i] != to_check[half_length + i]:
            return False
    return True


def solve1() -> None:
    answer = 0
    line = ''
    with open('input.txt', 'r') as f:
        line = f.readline()

    ranges = line.split(',')
    for rg in ranges:
        start, end = map(int, rg.split('-'))

        for i in range(start, end+1):
            to_check = str(i)
            if len(to_check) % 2 == 0 and repeats_twice(to_check):
                # print(i)
                answer += i
    print(answer)


def repeats(to_check: str) -> bool:
    chars = ""
    length = len(to_check)
    half_length = length // 2
    for i in range(half_length):
        chars += to_check[i]
        len_chars = len(chars)
        valid_pattern = True

        if length % len_chars != 0:
            continue

        for j in range(length // len_chars):
            start = j*len_chars
            if chars != to_check[start:start+len_chars]:
                valid_pattern = False
                break
        if valid_pattern:
            return True

    return False


def solve2() -> None:
    answer = 0
    line = ''
    with open('input.txt', 'r') as f:
        line = f.readline()

    ranges = line.split(',')
    for rg in ranges:
        start, end = map(int, rg.split('-'))

        for i in range(start, end+1):
            to_check = str(i)
            if repeats(to_check):
                answer += i
    print(answer)


solve1()
solve2()
