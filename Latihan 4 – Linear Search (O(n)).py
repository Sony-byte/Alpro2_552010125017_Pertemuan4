# Sony Iman Kurnia
# 552010125017
# 24 - April - 2026

data = [1, 3, 5, 7, 9, 11, 13]
target = int(input("Cari angka: "))
count = 0

for item in data:
    count += 1
    print(f"Langkah ke-{count}: cek {item}")
    
    if item == target:
        print("   Ditemukan")
        break

print("Jumlah langkah:", count)