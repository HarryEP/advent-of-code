def read_file(file_name: str) -> list[int]:
    """Reads the file and returns a list of integers."""
    with open(file_name) as file:
        data = file.read()
    return [int(x) for x in data.splitlines() if x.strip()]


def find_mode(data: list[int]) -> int:
    """Finds the mode of a data list."""
    counts = {}
    mode = 0
    highest = 0

    for container_id in data:
        counts[container_id] = counts.get(container_id, 0) + 1

        if counts[container_id] > highest:
            highest = counts[container_id]
            mode = container_id

    return mode


def remove_id(data: list[int], container_id: int) -> list[int]:
    """Removes all occurrences of a container ID."""
    return [x for x in data if x != container_id]


def multiply_ids(a: int, b: int, c: int) -> int:
    """Multiplies the 3 IDs."""
    return a * b * c


if __name__ == "__main__":
    data = read_file('2026/day1/sample1.txt')
    modes = []

    for i in range(3):
        mode = find_mode(data)
        modes.append(mode)
        data = remove_id(data, mode)

    print(modes)
    print(multiply_ids(*modes))
