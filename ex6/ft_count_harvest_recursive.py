def ft_count_harvest_recursive():
    days_input = int(input("Days until harvest: "))
    days_sequence = range(1, days_input + 1)

    def helper(index):
        if index == len(days_sequence):
            return
        print(f"Day {days_sequence[index]}")
        helper(index + 1)

    helper(0)
    print("Harvest time!")
