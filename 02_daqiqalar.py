try:
    jami_daqiqa = int(input("Daqiqalar sonini kiriting: "))
except ValueError:
    print("Xato: butun son kiriting.")
    raise SystemExit(1)

if jami_daqiqa < 0:
    print("Xato: daqiqalar soni manfiy bo‘lishi mumkin emas.")
    raise SystemExit(1)

soat = jami_daqiqa // 60
daqiqa = jami_daqiqa % 60

print(f"{jami_daqiqa} daqiqa = {soat} soat {daqiqa} daqiqa")
