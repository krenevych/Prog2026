suma = 0
# for i in range(3):
while True:
    x = input("a = (stop to finish) )")
    try:
        x = int(x) # може виникнути виключна ситуація
        suma += x
    except  ValueError as e:
        if x.lower() == "stop":
            break
        print(e)
        print("Потрібно задати ціле число")

print("suma =",suma)