def main():
    import sys

    input_data = sys.stdin.read().splitlines()

    def sum_of_squares(numbers, index=0, total=0):
        if index >= len(numbers):
            return total
        num = int(numbers[index])
        return sum_of_squares(numbers, index + 1, total + (num * num if num >= 0 else 0))

    def process_input(index, results=""):
        if index >= len(input_data):
            return results

        x = int(input_data[index])
        numbers = input_data[index + 1].split()
        result = sum_of_squares(numbers)

        return process_input(index + 2, results + (str(result) + "\n" if results else str(result)))

    output = process_input(1)
    sys.stdout.write(output + "\n")


main()
