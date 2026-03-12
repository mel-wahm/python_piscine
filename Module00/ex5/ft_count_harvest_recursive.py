def ft_count_harvest_recursive():
    x = int(input("Days until harvest: "))

    def helper(x):
        if x == 0:
            return
        helper(x - 1)
        print(f"Day {x}")

    helper(x)
    print("Harvest time!")
