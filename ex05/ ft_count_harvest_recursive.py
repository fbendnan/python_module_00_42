def ft_count_harvest_recursive():
    n = int(input("Days until harvest: "))
    def rec(day):
        if day > n :
            return
        print("Day :", day)
        rec(day + 1)
    rec(1)

# ft_count_harvest_recursive()