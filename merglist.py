def merge_list(a, b):
    c = []

    for i in a:
        c.append(i)

    for i in b:
        c.append(i)

    print("Merged List:", c)


list1 = [10, 20, 30]
list2 = [40, 50, 60]

merge_list(list1, list2)