def ft_harvest_total():
    y = 0
    for x in range(1, 4):
        y += int(input(f"Day {x} harvest: "))
    print(f"Total harvest: {y}")
