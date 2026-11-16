try:
    lst = [int(el) for el in input().split()]
    print(lst[3])
    d = {
        "a": lst[0],
        "b": lst[1],
    }
    print(d["addd"])
except IndexError:
    print("Список містить менше чотирьох елементів")
except KeyError: # IndexError + KeyError
    print("KeyError: словник не містить заданого ключа")
# except LookupError: # IndexError + KeyError
#     print("LookupError")