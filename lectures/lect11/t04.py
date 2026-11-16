lst = [1, 2, 3]

# for i in range(4):
while lst:
    try:
        print(lst.pop(), lst)
    except IndexError:
        break