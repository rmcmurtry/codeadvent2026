from pathlib import Path

def main():
    numbers = Path(__file__).with_name("input.txt").read_text().splitlines()
    counts = {}

    for number in numbers: 
        if number in counts:
            counts[number] = counts[number] + 1
        else:
            counts[number] = 1

    top_three = topThree(counts)
    
    product = 1
    for number, count in top_three:
        product = product * int(number)

    print(product)

    bottom_three = botThree(counts)
    
    bottomProd = 1
    for number, count in bottom_three:
        bottomProd = bottomProd * int(number)

    print(bottomProd)
    


def topThree(counts):
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    top_three = sorted_counts[:3]
    return top_three

def botThree(counts):
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=False)
    bottom_three = sorted_counts[:3]
    return bottom_three


if __name__ == "__main__":
    main()
