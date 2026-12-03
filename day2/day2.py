from pathlib import Path

def calculateDistance(inputs):
    waypoints = "roygbv"
    position = 0
    total = 0

    for waypoint in inputs:
        next_position = waypoints.index(waypoint)
        distance = next_position - position
        if distance <= 0:
            distance += len(waypoints)

        total += distance
        position = next_position

    return total


def setLongestOrder(inputs):
    longest_order = "rvbgyo"
    counts = {}
    rearranged = ""

    for waypoint in inputs:
        if waypoint in counts:
            counts[waypoint] += 1
        else:
            counts[waypoint] = 1

    for waypoint in longest_order:
        if waypoint in counts:
            rearranged += waypoint * counts[waypoint]

    return rearranged

def main():
    input = Path(__file__).with_name("input.txt").read_text().strip()

    P1 = calculateDistance(input)
    P2 = calculateDistance(setLongestOrder(input))

    print(f"P1: {P1} ")
    print(f"P2: {P2} ")

if __name__ == "__main__":
    main()