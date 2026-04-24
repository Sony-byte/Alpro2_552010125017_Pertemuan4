# Sony Iman Kurnia
# 552010125017
# 24 - April - 2026

n = int(input("Masukkan nilai n: "))
count = 0

for i in range(n):
    for j in range(n):
        count += 1
    print(f"Iterasi luar ke-{i+1}, total sementara = {count}")

print("Jumlah iterasi:", count)