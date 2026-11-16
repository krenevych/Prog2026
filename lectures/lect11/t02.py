try:
    n = input("n=")  # дві проблеми, користувач може задати не число, користувач може задати число, але нуль
    n = int(n)
    one_by_n = 1 / n
    print(one_by_n)
except ValueError:
    print("Заданий вираз не є числом")
except ZeroDivisionError:
    print("На нуль ділити не кашерно!")

pass