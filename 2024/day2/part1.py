def read_file(file_name: str) -> list[str]:
    '''file to read file with file_name as given'''
    with open(file_name) as file:
        data = file.read()
    return data.split('\n')


def check_report(info: str) -> bool:
    index = 0
    breakdown = info.split()
    current = 0
    higher = True
    length = len(breakdown)
    edited = False

    while index < length:
        level = int(breakdown[index])
        if index == 0:
            current = level
        elif index == 1:
            if level < current:
                higher = False

        if index > 0:
            prev_level = int(breakdown[index - 1])
            if level == prev_level:
                if edited:
                    return False
                breakdown.pop(index)
                edited = True
                length -= 1
                continue
            if higher:
                if not (1 <= level - current <= 3):
                    if edited:
                        return False
                    breakdown.pop(index)
                    edited = True
                    length -= 1
                    continue
            else:
                if not (1 <= current - level <= 3):
                    if edited:
                        return False
                    breakdown.pop(index)
                    edited = True
                    length -= 1
                    continue

        current = level
        index += 1

    return True


def count_safe(all_data: list[str]) -> int:
    '''counts the number of safe routes'''
    valids = 0
    for report in all_data:
        if check_report(report):
            valids += 1
    return valids


if __name__ == "__main__":
    data = read_file('day2/main.txt')
    print(count_safe(data))
