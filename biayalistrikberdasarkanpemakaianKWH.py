kwh = int(input("Masukkan kWh: "))
total = 0

# 100 pertama (500)
if kwh > 100:
    total += 100 * 500
    kwh -= 100
else:
    total += kwh * 500
    kwh = 0

# 200 berikutnya (1000)
if kwh > 0:
    if kwh > 200:
        total += 200 * 1000
        kwh -= 200
    else:
        total += kwh * 1000
        kwh = 0

# sisanya (2000)
if kwh > 0:
    total += kwh * 2000

print("Total biaya =", total)