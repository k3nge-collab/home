def count_numbers(data):
    if data == []:
        return 0
    f = data[0]
    r = data[1:]
    if type(f) == list:
        return count_numbers(f) + count_numbers(r)
    else:
        return 1 + count_numbers(r)
print("count_numbers([2, [5, 7], [], [9, [1, 3]]]) =", count_numbers([2, [5, 7], [], [9, [1, 3]]]))
print("count_numbers([]) =", count_numbers([]))
print("count_numbers([[], [[]]]) =", count_numbers([[], [[]]]))
print("count_numbers([1, [2, [3]], 4]) =", count_numbers([1, [2, [3]], 4]))